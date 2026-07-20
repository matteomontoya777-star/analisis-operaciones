import pandas as pd


# Orden de preferencia cuando hay varias relaciones válidas entre el
# mismo par de tablas (ej: clientes_productos <-> transacciones tiene
# 2 relaciones distintas). Se prioriza la más "fuerte".
PRIORIDAD_TIPO_RELACION = {
    "coincidencia_exacta": 0,
    "destino_subconjunto_de_origen": 1,
    "origen_subconjunto_de_destino": 1,
    "coincidencia_parcial": 2,
}


class MotorRelacionador:

    def __init__(self, consultor):
        self.consultor = consultor
        self._cache = {}

    def construir_dataframe(self, entidades):

        dataframes = {}

        for nombre in entidades:

            if nombre in self._cache:
                dataframes[nombre] = self._cache[nombre]
                continue

            entidad = self.consultor.obtener_entidad(nombre)

            if entidad is None:
                raise ValueError(f"Entidad no encontrada en el modelo: '{nombre}'")

            ruta = entidad["ruta"]

            if ruta.endswith(".csv"):
                df = pd.read_csv(ruta)

            elif ruta.endswith(".txt"):
                df = pd.read_csv(ruta, sep="|")

            elif ruta.endswith(".json"):
                df = pd.read_json(ruta)

            else:
                raise ValueError(f"Formato no soportado: {ruta}")

            self._cache[nombre] = df

            dataframes[nombre] = df

        return self._relacionar(dataframes)
    
    def obtener_entidad(self, nombre):
        """
        Retorna el DataFrame de una única entidad utilizando el mismo
        mecanismo de carga y caché del relacionador.
        """

        if nombre in self._cache:
            return self._cache[nombre]

        entidad = self.consultor.obtener_entidad(nombre)

        if entidad is None:
            raise ValueError(f"Entidad no encontrada en el modelo: '{nombre}'")

        ruta = entidad["ruta"]

        if ruta.endswith(".csv"):
            df = pd.read_csv(ruta)

        elif ruta.endswith(".txt"):
            df = pd.read_csv(ruta, sep="|")

        elif ruta.endswith(".json"):
            df = pd.read_json(ruta)

        else:
            raise ValueError(f"Formato no soportado: {ruta}")

        self._cache[nombre] = df

        return df

    # ============================================================
    # RELACIÓN / JOIN AUTOMÁTICO
    # ============================================================

    def _relacionar(self, dataframes):

        if len(dataframes) == 1:
            return next(iter(dataframes.values()))

        nombres = list(dataframes.keys())

        # Se parte de la primera entidad como base y se van uniendo
        # las demás, en el orden en que fueron solicitadas.
        nombre_base = nombres[0]
        df_resultado = dataframes[nombre_base]

        incorporadas = {nombre_base}
        pendientes = nombres[1:]

        # Se van incorporando tablas hasta que no quede ninguna
        # pendiente, o hasta que ninguna de las pendientes tenga
        # relación conocida con las ya incorporadas (ahí se falla
        # con un mensaje claro en vez de un merge incorrecto).
        while pendientes:

            progreso = False

            for nombre in list(pendientes):

                relacion = self._buscar_relacion(incorporadas, nombre)

                if relacion is None:
                    continue

                df_resultado = self._aplicar_join(
                    df_resultado,
                    dataframes[nombre],
                    relacion,
                    nombre
                )

                incorporadas.add(nombre)
                pendientes.remove(nombre)
                progreso = True

            if not progreso:
                raise ValueError(
                    "No se encontró relación conocida para unir "
                    f"{pendientes} con las entidades ya incorporadas "
                    f"{sorted(incorporadas)}. Revisa 02_relaciones.json "
                    "o especifica el join manualmente."
                )

        return df_resultado

    def _buscar_relacion(self, incorporadas, nombre_nuevo):
        """
        Busca, entre las relaciones conocidas de 'nombre_nuevo', alguna
        que lo conecte con una entidad ya incorporada al resultado.
        Si hay varias candidatas, se elige la de mayor prioridad
        (coincidencia_exacta > subconjunto > parcial) y se avisa.
        """

        relaciones = self.consultor.obtener_relaciones(nombre_nuevo) or []

        candidatas = []

        for relacion in relaciones:

            padre = relacion["tabla_padre"]
            hija = relacion["tabla_hija"]

            otra_tabla = padre if hija == nombre_nuevo else hija

            if padre != nombre_nuevo and hija != nombre_nuevo:
                continue

            if otra_tabla in incorporadas:
                candidatas.append(relacion)

        if not candidatas:
            return None

        if len(candidatas) > 1:
            candidatas.sort(
                key=lambda r: PRIORIDAD_TIPO_RELACION.get(r["tipo_relacion"], 99)
            )
            print(
                f"⚠️  Hay {len(candidatas)} relaciones posibles entre "
                f"'{nombre_nuevo}' y las entidades ya incorporadas. "
                f"Se usó: {candidatas[0]['columna_padre']} <-> "
                f"{candidatas[0]['columna_hija']} "
                f"({candidatas[0]['tabla_padre']} <-> {candidatas[0]['tabla_hija']})"
            )

        return candidatas[0]

    def _aplicar_join(self, df_izquierda, df_derecha, relacion, nombre_nuevo):
        """
        Une df_derecha (la tabla que se está incorporando) a
        df_izquierda (el resultado acumulado), usando las columnas
        que el descubridor de relaciones detectó.
        """

        padre = relacion["tabla_padre"]
        hija = relacion["tabla_hija"]

        if hija == nombre_nuevo:
            columna_derecha = relacion["columna_hija"]
            columna_izquierda = relacion["columna_padre"]
        else:
            columna_derecha = relacion["columna_padre"]
            columna_izquierda = relacion["columna_hija"]

        return pd.merge(
            df_izquierda,
            df_derecha,
            left_on=columna_izquierda,
            right_on=columna_derecha,
            how="left",
            suffixes=("", f"_{nombre_nuevo}")
        )