from pathlib import Path
import json
from clasificador import clasificar_columna
from exportador_excel import exportar_excel

REPORTES_DIR = Path("reportes")

INPUT_FILE = REPORTES_DIR / "01_perfil_entidades.json"
RELACIONES_FILE = REPORTES_DIR / "02_relaciones.json"
OUTPUT_FILE = REPORTES_DIR / "03_perfil_analitico.md"

def cargar_perfil():
    """Carga el archivo 01_perfil_entidades.json"""

    with open(INPUT_FILE, "r", encoding="utf-8") as archivo:
        return json.load(archivo)

def cargar_relaciones():

    if not RELACIONES_FILE.exists():
        return set()

    with open(RELACIONES_FILE, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    columnas_modelo = set()

    for relacion in datos["relaciones_encontradas"]:

        columnas_modelo.add(
            (
                relacion["tabla_padre"],
                relacion["columna_padre"]
            )
        )

        columnas_modelo.add(
            (
                relacion["tabla_hija"],
                relacion["columna_hija"]
            )
        )

    return columnas_modelo

def generar_documento(perfil, columnas_modelo):

    lineas = []

    lineas.append("# Perfil Analítico del Modelo de Datos\n")
    lineas.append("---\n")

    lineas.append(f"**Versión:** {perfil['version']}")
    lineas.append(f"**Fecha de análisis:** {perfil['fecha_analisis']}\n")

    lineas.append("## Resumen del modelo\n")

    lineas.append(f"- Entidades: {len(perfil['entidades'])}")

    total_columnas = sum(
        entidad["cantidad_columnas"]
        for entidad in perfil["entidades"].values()
    )

    lineas.append(f"- Total de columnas: {total_columnas}\n")    

    resumen_global = {
        "Métrica": 0,
        "Dimensión": 0,
        "Tiempo": 0,
        "Identificador": 0,
        "Estado": 0,
        "Atributo": 0,
    }

    for nombre_entidad, entidad in perfil["entidades"].items():

        lineas.append("---\n")

        lineas.append(f"# Entidad: {nombre_entidad}\n")

        lineas.append(f"**Archivo:** {entidad['archivo']}")

        lineas.append(f"**Filas:** {entidad['filas']}")

        lineas.append(f"**Columnas:** {entidad['cantidad_columnas']}\n")

        lineas.append("## Diccionario Analítico\n")

        lineas.append("| Columna | Tipo | Categoría | Relación | Uso recomendado |")
        lineas.append("|----------|------|-----------|-----------|-----------------|")
    
        resumen = {
            "Métrica": 0,
            "Dimensión": 0,
            "Tiempo": 0,
            "Identificador": 0,
            "Estado": 0,
            "Atributo": 0
        }

        for columna in entidad["todas_columnas"]:

            categoria, uso = clasificar_columna(
                columna["columna"],
                columna["dtype"]
            )

            participa_relacion = "✅ Sí"

            if (
                nombre_entidad,
                columna["columna"]
            ) not in columnas_modelo:
                participa_relacion = "❌ No"

            resumen[categoria] += 1
            resumen_global[categoria] += 1

            lineas.append(
                f"| {columna['columna']} | "
                f"{columna['dtype']} | "
                f"{categoria} | "
                f"{participa_relacion} | "
                f"{uso} |"
            )
        
        lineas.append("\n")

        lineas.append("## Resumen Analítico\n")

        lineas.append(f"- Métricas: {resumen['Métrica']}")
        lineas.append(f"- Dimensiones: {resumen['Dimensión']}")
        lineas.append(f"- Campos temporales: {resumen['Tiempo']}")
        lineas.append(f"- Identificadores: {resumen['Identificador']}")
        lineas.append(f"- Estados: {resumen['Estado']}")
        lineas.append(f"- Atributos: {resumen['Atributo']}\n")

        lineas.append("")
        lineas.append("### Distribución Analítica")
        lineas.append("")
        lineas.append(f"- Métricas: {resumen_global['Métrica']}")
        lineas.append(f"- Dimensiones: {resumen_global['Dimensión']}")
        lineas.append(f"- Campos temporales: {resumen_global['Tiempo']}")
        lineas.append(f"- Identificadores: {resumen_global['Identificador']}")
        lineas.append(f"- Estados: {resumen_global['Estado']}")
        lineas.append(f"- Atributos: {resumen_global['Atributo']}")
        lineas.append(f"- Relaciones detectadas: {len(columnas_modelo)}")
        lineas.append("")
        lineas.append("---")

        lineas.append("")
        lineas.append("## Potencial Analítico")
        lineas.append("")

        if resumen["Métrica"] > 0:
            lineas.append(
                f"✓ Construcción de indicadores ({resumen['Métrica']} métricas)"
            )

        if resumen["Dimensión"] > 0:
            lineas.append(
                f"✓ Segmentación mediante {resumen['Dimensión']} dimensiones"
            )

        if resumen["Tiempo"] > 0:
            lineas.append("✓ Análisis temporal")

        relaciones_entidad = 0

        for entidad_relacion, _ in columnas_modelo:
            if entidad_relacion == nombre_entidad:
                relaciones_entidad += 1

        if relaciones_entidad > 0:
            lineas.append(
                f"✓ Integración con otras entidades ({relaciones_entidad} columnas relacionadas)"
            )

        if resumen["Métrica"] >= 3:
            lineas.append("✓ Construcción de KPIs financieros")

        lineas.append("")
        lineas.append("---")

    return lineas

def guardar_documento(lineas):

    with open(OUTPUT_FILE, "w", encoding="utf-8") as archivo:
        archivo.write("\n".join(lineas))

def main():

    perfil = cargar_perfil()

    columnas_modelo = cargar_relaciones()

    lineas = generar_documento(
    perfil,
    columnas_modelo
    )

    guardar_documento(lineas)

    print(f"\nDocumento generado correctamente:\n{OUTPUT_FILE}")

    exportar_excel(
        perfil,
        columnas_modelo,
        REPORTES_DIR / "03_perfil_analitico.xlsx"
    )

    print(f"\nDocumento generado correctamente:\n{REPORTES_DIR / '03_perfil_analitico.xlsx'}")

if __name__ == "__main__":
    main()