import pandas as pd


def join_inner(df_izquierda, df_derecha, izquierda, derecha):
    return pd.merge(
        df_izquierda,
        df_derecha,
        left_on=izquierda,
        right_on=derecha,
        how="inner"
    )


def join_left(df_izquierda, df_derecha, izquierda, derecha):
    return pd.merge(
        df_izquierda,
        df_derecha,
        left_on=izquierda,
        right_on=derecha,
        how="left"
    )


def join_right(df_izquierda, df_derecha, izquierda, derecha):
    return pd.merge(
        df_izquierda,
        df_derecha,
        left_on=izquierda,
        right_on=derecha,
        how="right"
    )


def join_outer(df_izquierda, df_derecha, izquierda, derecha):
    return pd.merge(
        df_izquierda,
        df_derecha,
        left_on=izquierda,
        right_on=derecha,
        how="outer"
    )