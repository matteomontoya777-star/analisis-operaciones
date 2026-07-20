from clasificador import clasificar_columna
from openpyxl import Workbook


def exportar_excel(perfil, columnas_modelo, ruta_salida):
    wb = Workbook()

    # Hoja Resumen
    ws = wb.active
    ws.title = "Resumen"

    hoja = wb.active
    hoja.title = "Resumen"

    hoja.append(["Indicador", "Valor"])

    total_columnas = 0

    resumen_global = {
        "Métrica": 0,
        "Dimensión": 0,
        "Tiempo": 0,
        "Identificador": 0,
        "Estado": 0,
        "Atributo": 0,
    }

    for entidad in perfil["entidades"].values():

        total_columnas += entidad["cantidad_columnas"]

        for columna in entidad["todas_columnas"]:

            categoria, _ = clasificar_columna(
                columna["columna"],
                columna["dtype"]
            )

            resumen_global[categoria] += 1

    hoja.append(["Entidades", len(perfil["entidades"])])
    hoja.append(["Total de columnas", total_columnas])
    hoja.append(["Métricas", resumen_global["Métrica"]])
    hoja.append(["Dimensiones", resumen_global["Dimensión"]])
    hoja.append(["Campos temporales", resumen_global["Tiempo"]])
    hoja.append(["Identificadores", resumen_global["Identificador"]])
    hoja.append(["Estados", resumen_global["Estado"]])
    hoja.append(["Atributos", resumen_global["Atributo"]])
    hoja.append(["Relaciones detectadas", len(columnas_modelo)])

    for nombre_entidad, entidad in perfil["entidades"].items():

        hoja = wb.create_sheet(title=nombre_entidad)

        hoja.append([
            "Columna",
            "Tipo",
            "Categoría",
            "Relación",
            "Uso recomendado"
        ])

        for columna in entidad["todas_columnas"]:

            categoria, uso = clasificar_columna(
                columna["columna"],
                columna["dtype"]
            )

            participa_relacion = (
                "✅ Sí"
                if (nombre_entidad, columna["columna"]) in columnas_modelo
                else "❌ No"
            )

            hoja.append([
                columna["columna"],
                columna["dtype"],
                categoria,
                participa_relacion,
                uso
            ])

    wb.save(ruta_salida)