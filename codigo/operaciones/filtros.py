def filtrar_igual(df, columna, valor):
    """
    Retorna los registros donde la columna es igual al valor indicado.
    """
    return df[df[columna] == valor]


def filtrar_diferente(df, columna, valor):
    """
    Retorna los registros donde la columna es diferente al valor indicado.
    """
    return df[df[columna] != valor]


def filtrar_rango(df, columna, minimo, maximo):
    """
    Retorna los registros cuyo valor esté dentro del rango indicado.
    """
    return df[
        (df[columna] >= minimo) &
        (df[columna] <= maximo)
    ]


def filtrar_contiene(df, columna, texto):
    """
    Retorna los registros donde la columna contiene el texto indicado.
    """
    return df[
        df[columna]
        .astype(str)
        .str.contains(texto, case=False, na=False)
    ]