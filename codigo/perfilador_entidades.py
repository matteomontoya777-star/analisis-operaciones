import json
from datetime import datetime

from pathlib import Path

import pandas as pd


def analizar_entidad(ruta_archivo: str, separador: str = ",") -> pd.DataFrame:
    """
    Carga un archivo según su extensión.

    Soporta:
    - CSV
    - TXT delimitado
    - JSON
    - XLSX
    """

    ruta = Path(ruta_archivo)

    if not ruta.exists():
        raise FileNotFoundError(f"No existe el archivo: {ruta}")

    extension = ruta.suffix.lower()

    if extension == ".csv":
        return pd.read_csv(ruta, sep=separador)

    elif extension == ".txt":
        return pd.read_csv(ruta, sep=separador)

    elif extension == ".json":
        return pd.read_json(ruta)

    elif extension in [".xlsx", ".xls"]:
        return pd.read_excel(ruta)

    else:
        raise ValueError(f"Formato no soportado: {extension}")

def construir_perfil(
    ruta_archivo: Path,
    df: pd.DataFrame,
    posibles_llaves: list,
    todas_columnas: list
) -> dict:

    return {

        "archivo": ruta_archivo.name,

        "ruta": str(ruta_archivo).replace("\\", "/"),

        "extension": ruta_archivo.suffix.lower(),

        "filas": int(df.shape[0]),

        "cantidad_columnas": int(df.shape[1]),

        # Columnas únicas y sin nulos: candidatas a ser PK de esta tabla
        "posibles_llaves": posibles_llaves,

        # TODAS las columnas (únicas o no): necesarias para detectar FKs,
        # ya que una llave foránea casi nunca es única en la tabla hija
        # (ej: company_id se repite en la tabla de transacciones)
        "todas_columnas": todas_columnas

    }

def auditar_archivo(ruta_archivo: str, separador: str = ",") -> dict:

    ruta = Path(ruta_archivo)

    df = analizar_entidad(ruta_archivo, separador)

    print("\n" + "=" * 70)
    print(f"ARCHIVO: {ruta.name}")
    print("=" * 70)

    print("\n📊 INFORMACIÓN GENERAL")
    print("-" * 70)
    print(f"Filas: {df.shape[0]:,}")
    print(f"Columnas: {df.shape[1]}")

    print("\n📋 COLUMNAS")
    print("-" * 70)
    print(df.columns.tolist())

    print("\n🔎 TIPOS DE DATOS")
    print("-" * 70)
    print(df.dtypes)

    print("\n❗ VALORES NULOS")
    print("-" * 70)
    print(df.isnull().sum())

    print("\n📌 DUPLICADOS")
    print("-" * 70)
    df_duplicados = normalizar_columnas_complejas(df)

    print(f"Registros duplicados: {df_duplicados.duplicated().sum()}")

    print("\n👀 PRIMEROS 5 REGISTROS")
    print("-" * 70)
    print(df.head())

    print("\n👀 ÚLTIMOS 5 REGISTROS")
    print("-" * 70)
    print(df.tail())

    print("\n📈 ESTADÍSTICAS")
    print("-" * 70)
    df_describe = normalizar_columnas_complejas(df)

    print(df_describe.describe(include="all").transpose())

    print("\n🔑 POSIBLES LLAVES")
    print("-" * 70)

    posibles_llaves = obtener_posibles_llaves(df)

    if posibles_llaves:

        for llave in posibles_llaves:
            print(f"• {llave['columna']} ({llave['dtype']})")

    else:
        print("No se encontraron posibles llaves.")

    todas_columnas = obtener_todas_columnas(df)

    return {

        "dataframe": df,

        "posibles_llaves": posibles_llaves,

        "todas_columnas": todas_columnas

    }

def normalizar_columnas_complejas(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convierte columnas que contienen dict o list a texto para
    permitir operaciones como duplicated(), describe() o is_unique().
    """

    copia = df.copy()

    for columna in copia.columns:

        if copia[columna].apply(
            lambda x: isinstance(x, (dict, list))
        ).any():

            copia[columna] = copia[columna].astype(str)

    return copia

def obtener_posibles_llaves(df: pd.DataFrame) -> list:
    """
    Devuelve las columnas cuyos valores son únicos y sin nulos,
    junto con su dtype. Estas son candidatas a ser llave primaria
    de esta tabla.
    """

    df_llaves = normalizar_columnas_complejas(df)

    posibles_llaves = []

    for columna in df_llaves.columns:

        sin_nulos = df_llaves[columna].isnull().sum() == 0

        es_unica = df_llaves[columna].is_unique

        if es_unica and sin_nulos:

            posibles_llaves.append({
                "columna": columna,
                "dtype": str(df[columna].dtype)
            })

    return posibles_llaves

def obtener_todas_columnas(df: pd.DataFrame) -> list:
    """
    Devuelve TODAS las columnas de la tabla con su dtype, sin importar
    si son únicas o no.

    Necesario para detectar relaciones tipo llave foránea: una FK en la
    tabla "hija" casi nunca es única (ej: varias transacciones pueden
    pertenecer a la misma compañía), por lo que nunca aparecería en
    'posibles_llaves'. Al guardar todas las columnas, el script de
    relaciones puede comparar la llave única de la tabla "padre" contra
    esta lista completa de la tabla "hija".
    """

    return [
        {
            "columna": columna,
            "dtype": str(df[columna].dtype)
        }
        for columna in df.columns
    ]

def guardar_perfil(perfiles: dict):

    carpeta = Path(__file__).resolve().parent.parent / "reportes"

    carpeta.mkdir(exist_ok=True)

    ruta = carpeta / "01_perfil_entidades.json"

    salida = {

        "fecha_analisis": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        "version": "2.0",

        "entidades": perfiles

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

    print("\nPerfil guardado correctamente.")

    print(ruta)

if __name__ == "__main__":

    BASE_DIR = Path(__file__).resolve().parent.parent

    carpeta = BASE_DIR / "datos" / "entrada"

    perfiles = {}

    for archivo in carpeta.iterdir():

        if archivo.suffix.lower() not in [
            ".csv",
            ".txt",
            ".json",
            ".xlsx",
            ".xls"
        ]:
            continue

        separador = "|"

        if archivo.suffix.lower() != ".txt":
            separador = ","

        resultado = auditar_archivo(
            str(archivo),
            separador
        )

        perfiles[archivo.stem] = construir_perfil(

            archivo,

            resultado["dataframe"],

            resultado["posibles_llaves"],

            resultado["todas_columnas"]

        )

    guardar_perfil(perfiles)