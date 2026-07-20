import json
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTES_DIR = BASE_DIR / "reportes"


# ============================================================
# CARGA DE ARCHIVOS
# ============================================================

def analizar_entidad(ruta_archivo: str, separador: str = ",") -> pd.DataFrame:
    """
    Carga un archivo según su extensión.
    """

    ruta = Path(ruta_archivo)

    extension = ruta.suffix.lower()

    if extension == ".csv":
        return pd.read_csv(ruta, sep=separador)

    elif extension == ".txt":
        return pd.read_csv(ruta, sep=separador)

    elif extension == ".json":
        return pd.read_json(ruta)

    elif extension in [".xlsx", ".xls"]:
        return pd.read_excel(ruta)

    raise ValueError(f"Formato no soportado: {extension}")


# ============================================================
# PERFIL
# ============================================================

def leer_perfil():

    ruta = REPORTES_DIR / "01_perfil_entidades.json"

    with open(
        ruta,
        "r",
        encoding="utf-8"
    ) as archivo:

        return json.load(archivo)


# ============================================================
# UTILIDADES DE TIPO
# ============================================================

def categoria_dtype(dtype_str: str) -> str:
    """
    Agrupa dtypes de pandas en categorías amplias para poder comparar
    columnas aunque no tengan exactamente el mismo dtype
    (ej: int64 vs float64, o object vs string).
    """

    dtype_str = dtype_str.lower()

    if "int" in dtype_str or "float" in dtype_str:
        return "numerico"

    elif "object" in dtype_str or "string" in dtype_str:
        return "texto"

    elif "datetime" in dtype_str:
        return "fecha"

    elif "bool" in dtype_str:
        return "booleano"

    else:
        return "otro"


# ============================================================
# COMPARACIÓN
# ============================================================

def normalizar_serie(serie: pd.Series) -> set:
    """
    Convierte una serie a un set de strings normalizados, para poder
    comparar valores sin importar si el dtype original era int, float
    u object (ej: 1001 vs "1001" vs "1001 ", o 1001 vs 1001.0).
    """

    def limpiar(valor):
        # Evita que 1001.0 (float) se compare distinto a 1001 (int)
        if isinstance(valor, float) and valor.is_integer():
            valor = int(valor)
        return str(valor).strip().lower()

    return set(
        serie.dropna().apply(limpiar)
    )


def tipo_relacion(set_origen: set, set_destino: set) -> str | None:
    """
    Determina si hay relación entre dos columnas y de qué tipo,
    usando comparación de conjuntos (sin porcentajes).
    """

    if not set_origen or not set_destino:
        return None

    interseccion = set_origen & set_destino

    if not interseccion:
        return None

    if set_origen == set_destino:
        return "coincidencia_exacta"

    elif set_origen.issubset(set_destino):
        return "origen_subconjunto_de_destino"

    elif set_destino.issubset(set_origen):
        return "destino_subconjunto_de_origen"

    else:
        return "coincidencia_parcial"


# ============================================================
# DESCUBRIMIENTO
# ============================================================

def cargar_dataframes(entidades: dict) -> dict:
    """
    Carga todos los archivos originales una sola vez y los deja
    en memoria, para no releer el mismo archivo múltiples veces
    durante las comparaciones por pares.
    """

    dataframes = {}

    for nombre, entidad in entidades.items():

        separador = "|" if entidad["extension"] == ".txt" else ","

        try:
            dataframes[nombre] = analizar_entidad(
                entidad["ruta"],
                separador
            )

        except FileNotFoundError:
            print(
                f"⚠️  No se encontró el archivo original: "
                f"{entidad['ruta']} — se omite '{nombre}'"
            )

    return dataframes


def comparar_llave_contra_todas_columnas(
    nombre_llave: str,
    columna_llave: str,
    dtype_llave: str,
    set_llave: set,
    nombre_otra_tabla: str,
    columnas_otra_tabla: list,
    df_otra_tabla: pd.DataFrame,
    debug: bool
) -> list:
    """
    Compara una llave candidata (probable PK) contra TODAS las columnas
    de otra tabla, sin filtrar por unicidad del lado destino. Esto es
    lo que permite detectar FKs, ya que una FK casi nunca es única en
    la tabla que la contiene.
    """

    encontradas = []

    for columna in columnas_otra_tabla:

        columna_destino = columna["columna"]
        dtype_destino = columna["dtype"]

        if categoria_dtype(dtype_llave) != categoria_dtype(dtype_destino):
            continue

        set_destino = normalizar_serie(df_otra_tabla[columna_destino])

        relacion = tipo_relacion(set_llave, set_destino)

        if debug:
            muestra_llave = list(set_llave)[:3]
            muestra_destino = list(set_destino)[:3]
            interseccion = len(set_llave & set_destino)
            print(
                f"  [{nombre_llave}] {columna_llave} vs "
                f"[{nombre_otra_tabla}] {columna_destino}: "
                f"interseccion={interseccion}, "
                f"muestra_llave={muestra_llave}, "
                f"muestra_destino={muestra_destino}"
            )

        if relacion is not None:

            encontradas.append({

                "tabla_padre": nombre_llave,

                "columna_padre": columna_llave,

                "tabla_hija": nombre_otra_tabla,

                "columna_hija": columna_destino,

                "dtype_padre": dtype_llave,

                "dtype_hija": dtype_destino,

                "resultado": "relacion_encontrada",

                "tipo_relacion": relacion

            })

    return encontradas


def descubrir_relaciones(perfil: dict, debug: bool = False) -> list:

    entidades = perfil["entidades"]

    dataframes = cargar_dataframes(entidades)

    nombres = [n for n in entidades.keys() if n in dataframes]

    if debug:
        print("\n" + "=" * 70)
        print("MODO DEBUG — llaves candidatas cargadas por archivo")
        print("=" * 70)
        for nombre in nombres:
            llaves = entidades[nombre]["posibles_llaves"]
            print(f"\n{nombre}:")
            if not llaves:
                print("  ⚠️  Sin llaves candidatas — revisar script 1")
            for llave in llaves:
                print(f"  • {llave['columna']} ({llave['dtype']})")

    resultados = []

    for i in range(len(nombres)):

        nombre_a = nombres[i]

        entidad_a = entidades[nombre_a]

        df_a = dataframes[nombre_a]

        for j in range(i + 1, len(nombres)):

            nombre_b = nombres[j]

            entidad_b = entidades[nombre_b]

            df_b = dataframes[nombre_b]

            print(f"\nComparando {nombre_a} <-> {nombre_b}")

            # Dirección 1: llave candidata de A (padre) vs todas las
            # columnas de B (posible hija con FK no única)
            for llave_a in entidad_a["posibles_llaves"]:

                set_a = normalizar_serie(df_a[llave_a["columna"]])

                resultados.extend(
                    comparar_llave_contra_todas_columnas(
                        nombre_a,
                        llave_a["columna"],
                        llave_a["dtype"],
                        set_a,
                        nombre_b,
                        entidad_b["todas_columnas"],
                        df_b,
                        debug
                    )
                )

            # Dirección 2: llave candidata de B (padre) vs todas las
            # columnas de A (posible hija con FK no única)
            for llave_b in entidad_b["posibles_llaves"]:

                set_b = normalizar_serie(df_b[llave_b["columna"]])

                resultados.extend(
                    comparar_llave_contra_todas_columnas(
                        nombre_b,
                        llave_b["columna"],
                        llave_b["dtype"],
                        set_b,
                        nombre_a,
                        entidad_a["todas_columnas"],
                        df_a,
                        debug
                    )
                )

    return deduplicar_resultados(resultados)


def deduplicar_resultados(resultados: list) -> list:
    """
    Cuando dos columnas únicas (PK-PK) matchean entre sí, la relación
    se detecta en ambas direcciones (A->B y B->A) y queda duplicada.
    Esta función deja solo una entrada por par no ordenado de columnas.
    """

    vistos = set()
    unicos = []

    for r in resultados:

        clave = frozenset([
            (r["tabla_padre"], r["columna_padre"]),
            (r["tabla_hija"], r["columna_hija"])
        ])

        if clave not in vistos:
            vistos.add(clave)
            unicos.append(r)

    return unicos


# ============================================================
# SALIDA
# ============================================================

def guardar_relaciones(relaciones: list):

    REPORTES_DIR.mkdir(exist_ok=True)

    ruta = REPORTES_DIR / "02_relaciones.json"

    salida = {

        "relaciones_encontradas": relaciones

    }

    with open(
        ruta,
        "w",
        encoding="utf-8"
    ) as archivo:

        json.dump(
            salida,
            archivo,
            indent=4,
            ensure_ascii=False
        )

    print("\nRelaciones guardadas correctamente.")

    print(ruta)

    print(f"\nRelaciones encontradas: {len(relaciones)}")


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    perfil = leer_perfil()

    # Cambia a True temporalmente para ver el detalle de cada comparación
    relaciones = descubrir_relaciones(perfil, debug=True)

    guardar_relaciones(relaciones)