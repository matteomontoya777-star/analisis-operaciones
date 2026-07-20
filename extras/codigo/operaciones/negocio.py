def total_transacciones(df):
    """
    Retorna el número total de transacciones.
    """
    return len(df)


def clientes_unicos(df):
    """
    Retorna la cantidad de clientes únicos.
    """
    return df["client_ref_id"].nunique()


def ticket_promedio(df):
    """
    Retorna el valor promedio de las transacciones.
    """
    return df["transaction_value"].mean()


def tasa_reversion(df):
    """
    Calcula el porcentaje de transacciones reversadas.
    """

    total = len(df)

    if total == 0:
        return 0

    reversadas = df["reversal_flag"].sum()

    return (reversadas / total) * 100