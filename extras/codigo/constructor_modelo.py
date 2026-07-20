import json
from pathlib import Path


# ============================
# Configuración de rutas
# ============================

BASE_DIR = Path(__file__).resolve().parent.parent

REPORTES_DIR = BASE_DIR / "reportes"

PERFILES_FILE = REPORTES_DIR / "01_perfil_entidades.json"
RELACIONES_FILE = REPORTES_DIR / "02_relaciones.json"

MODELO_FILE = REPORTES_DIR / "03_modelo_datos.json"


# ============================
# Lectura de archivos
# ============================

def cargar_perfiles():
    """Carga el perfil de entidades generado en el Sprint 1."""

    with open(PERFILES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def cargar_relaciones():
    """Carga las relaciones descubiertas en el Sprint 2."""

    with open(RELACIONES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# ============================
# Construcción del modelo
# ============================

def crear_entidades(perfiles):
    """
    Construye el catálogo de entidades a partir del perfil generado
    durante el Sprint 1.
    """

    entidades = {}

    for nombre_entidad, datos in perfiles["entidades"].items():

        entidades[nombre_entidad] = {

            "nombre": nombre_entidad,

            "archivo": datos["archivo"],

            "ruta": datos["ruta"],

            "extension": datos["extension"],

            "llaves_primarias": datos["posibles_llaves"],

            "columnas": datos["todas_columnas"],

            "padres": [],

            "hijos": [],

            "relaciones": []

        }

    return entidades


def crear_relaciones(entidades, relaciones):
    for relacion in relaciones["relaciones_encontradas"]:

        padre = relacion["tabla_padre"]
        hijo = relacion["tabla_hija"]

        if padre not in entidades or hijo not in entidades:
            print(f"⚠️  Relación ignorada, entidad no encontrada: {padre} -> {hijo}")
            continue

        if hijo not in entidades[padre]["hijos"]:
            entidades[padre]["hijos"].append(hijo)

        if padre not in entidades[hijo]["padres"]:
            entidades[hijo]["padres"].append(padre)

        entidades[padre]["relaciones"].append(relacion)
        entidades[hijo]["relaciones"].append(relacion)

    return entidades


def construir_modelo(perfiles, entidades, relaciones):
    """
    Construye el modelo semántico consolidado.
    """

    modelo = {

        "version": "1.0",

        "fecha_generacion": perfiles["fecha_analisis"],

        "estadisticas": {

            "total_entidades": len(entidades),

            "total_relaciones": len(relaciones["relaciones_encontradas"])

        },

        "entidades": entidades,

        "relaciones": relaciones["relaciones_encontradas"]

    }

    return modelo


def guardar_modelo(modelo):
    REPORTES_DIR.mkdir(exist_ok=True)
    with open(MODELO_FILE, "w", encoding="utf-8") as f:
        json.dump(modelo, f, indent=4, ensure_ascii=False)


# ============================
# Main
# ============================

def main():

    perfiles = cargar_perfiles()
    relaciones = cargar_relaciones()
    entidades = crear_entidades(perfiles)
    entidades = crear_relaciones(entidades, relaciones)
    modelo = construir_modelo(
    perfiles,
    entidades,
    relaciones
    )

    guardar_modelo(modelo)

    print("=" * 60)
    print("SPRINT 3 - CONSTRUCTOR DEL MODELO")
    print("=" * 60)

    print()

    print("Modelo construido correctamente.")

    print(f"Entidades : {modelo['estadisticas']['total_entidades']}")
    print(f"Relaciones: {modelo['estadisticas']['total_relaciones']}")

    print()

    print(f"Archivo generado: {MODELO_FILE}") 

if __name__ == "__main__":
    main()