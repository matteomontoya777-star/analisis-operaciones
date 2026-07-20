import pandas as pd

from operaciones.registro import OPERACIONES
from consultor_modelo import ConsultorModelo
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

def main():

    motor = MotorMetricas()

    motor.cargar_modelo()

    # pruebas
    print("\n--- TOTAL TRANSACCIONES ---")

    print(
        motor.ejecutar(
            operacion="total_transacciones",
            entidades="transacciones"
        )
    )

    print("\n--- CLIENTES ÚNICOS ---")

    print(
        motor.ejecutar(
            operacion="clientes_unicos",
            entidades="transacciones"
        )
    )

    print("\n--- TICKET PROMEDIO ---")

    print(
        motor.ejecutar(
            operacion="ticket_promedio",
            entidades="transacciones"
        )
    )

    print("\n--- TASA REVERSIÓN ---")

    print(
        motor.ejecutar(
            operacion="tasa_reversion",
            entidades="transacciones"
        )
    )

if __name__ == "__main__":
    main()