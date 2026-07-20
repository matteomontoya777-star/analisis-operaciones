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
        """
        Ejecuta una operación (contar, sumar, promedio, minimo, maximo)
        sobre una o varias entidades relacionadas.

        'entidades' puede ser:
        - un string con el nombre de una sola entidad: "transacciones"
        - una lista de entidades a unir: ["clientes_productos", "transacciones"]

        Cuando se pasa más de una entidad, se unen automáticamente
        usando las relaciones descubiertas en 02_relaciones.json
        (ver MotorRelacionador._relacionar).
        """

        if isinstance(entidades, str):
            entidades = [entidades]

        df = self.relacionador.construir_dataframe(entidades)

        resultado = self._ejecutar_operacion(
            operacion,
            df,
            parametros
        )

        return {
            "operacion": operacion,
            "entidades": entidades,
            "parametros": parametros,
            "resultado": resultado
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
    print(
        motor.ejecutar(
            operacion="agrupar_promedio",
            entidades="transacciones",
            parametros={
                "grupo": "transaction_type",
                "columna": "transaction_value"
            }
        )
    )

if __name__ == "__main__":
    main()