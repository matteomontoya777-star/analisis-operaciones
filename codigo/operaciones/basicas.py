def contar(df):
    return len(df)


def sumar(df, columna):
    return float(df[columna].sum())


def promedio(df, columna):
    return float(df[columna].mean())


def minimo(df, columna):
    return float(df[columna].min())


def maximo(df, columna):
    return float(df[columna].max())