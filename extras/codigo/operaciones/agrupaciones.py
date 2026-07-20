def agrupar_contar(df, columna):
    return (
        df.groupby(columna)
          .size()
          .reset_index(name="conteo")
    )


def agrupar_sumar(df, grupo, columna):
    return (
        df.groupby(grupo)[columna]
          .sum()
          .reset_index(name="suma")
    )


def agrupar_promedio(df, grupo, columna):
    return (
        df.groupby(grupo)[columna]
          .mean()
          .reset_index(name="promedio")
    )


def agrupar_maximo(df, grupo, columna):
    return (
        df.groupby(grupo)[columna]
          .max()
          .reset_index(name="maximo")
    )