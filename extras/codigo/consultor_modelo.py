import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

REPORTES_DIR = BASE_DIR / "reportes"

MODELO_FILE = REPORTES_DIR / "03_modelo_datos.json"

class ConsultorModelo:

    def __init__(self):
        self.modelo = None

    def cargar_modelo(self):
        with open(MODELO_FILE, "r", encoding="utf-8") as f:
            self.modelo = json.load(f)
    
    def obtener_entidades(self):
    
        return list(self.modelo["entidades"].keys())
    
    def obtener_entidad(self, nombre_entidad):
    
        return self.modelo["entidades"].get(nombre_entidad)
    
    def obtener_padres(self, nombre_entidad):
    
        entidad = self.obtener_entidad(nombre_entidad)

        if entidad is None:
            return None

        return entidad["padres"]

    def obtener_hijos(self, nombre_entidad):
    
        entidad = self.obtener_entidad(nombre_entidad)

        if entidad is None:
            return None

        return entidad["hijos"]
    
    def obtener_relaciones(self, nombre_entidad):

        entidad = self.obtener_entidad(nombre_entidad)

        if entidad is None:
            return None

        return entidad["relaciones"]

def main():

    consultor = ConsultorModelo()

    consultor.cargar_modelo()

    print("=" * 60)
    print("SPRINT 3.2 - CONSULTOR DEL MODELO")
    print("=" * 60)
    print()

    print("Modelo cargado correctamente.")
    print()

    print(f"Entidades : {len(consultor.obtener_entidades())}")
    print(f"Relaciones: {len(consultor.modelo['relaciones'])}")

    print()

    print("Entidades disponibles:")

    for entidad in consultor.obtener_entidades():
        print(f" - {entidad}")

    print()
    print("Consultor listo para realizar consultas sobre el modelo.")

if __name__ == "__main__":
    main()