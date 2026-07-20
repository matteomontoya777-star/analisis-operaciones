import pandas as pd

OPERACIONES_JOIN = {
    "join_inner",
    "join_left",
    "join_right",
    "join_outer"
}

from extras.codigo.operaciones.registro import OPERACIONES
from extras.codigo.consultor_modelo import ConsultorModelo
from motor_relacionador import MotorRelacionador


class MotorMetricas:

    def __init__(self):
        self.consultor = ConsultorModelo()
        self.relacionador = MotorRelacionador(self.consultor)

    def cargar_modelo(self):
        self.consultor.cargar_modelo()

    def ejecutar(self, operacion, entidades, parametros=None):

        if isinstance(entidades, str):
            entidades = [entidades]

        if operacion in OPERACIONES_JOIN:

            if len(entidades) != 2:
                raise ValueError(
                    "Las operaciones JOIN requieren exactamente dos entidades."
                )

            df_izquierda = self.relacionador.obtener_entidad(entidades[0])
            df_derecha = self.relacionador.obtener_entidad(entidades[1])

            resultado = self._ejecutar_join(
                operacion,
                df_izquierda,
                df_derecha,
                parametros
            )

        else:

            df = self.relacionador.construir_dataframe(entidades)

            resultado = self._ejecutar_operacion(
                operacion,
                df,
                parametros
            )

        if isinstance(resultado, pd.DataFrame):

            respuesta = {
                "filas": len(resultado),
                "columnas": len(resultado.columns),
                "preview": resultado.head(10)
            }

        else:

            respuesta = resultado

        return {
            "operacion": operacion,
            "entidades": entidades,
            "parametros": parametros,
            "resultado": respuesta
        }

    def _ejecutar_operacion(self, operacion, df, parametros=None):

        funcion = OPERACIONES.get(operacion)

        if funcion is None:
            raise ValueError(f"Operación no soportada: {operacion}")

        if parametros is None:
            parametros = {}

        return funcion(df, **parametros)
    
    def _ejecutar_join(
        self,
        operacion,
        df_izquierda,
        df_derecha,
        parametros=None
    ):

        funcion = OPERACIONES.get(operacion)

        if funcion is None:
            raise ValueError(
                f"Operación no soportada: {operacion}"
            )

        if parametros is None:
            parametros = {}

        return funcion(
            df_izquierda,
            df_derecha,
            **parametros
        )

def main():

    motor = MotorMetricas()

    motor.cargar_modelo()

    # pruebas
    resultado = motor.ejecutar(
        operacion="join_inner",
        entidades=[
            "clientes_productos",
            "transacciones"
        ],
        parametros={
            "izquierda": "merchant_ref",
            "derecha": "merchant_ref"
        }
    )

    print(resultado)

if __name__ == "__main__":
    main()