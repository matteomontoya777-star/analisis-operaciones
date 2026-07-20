from operaciones.basicas import (
    contar,
    sumar,
    promedio,
    minimo,
    maximo
)

from operaciones.agrupaciones import (
    agrupar_contar,
    agrupar_sumar,
    agrupar_promedio,
    agrupar_maximo
)

OPERACIONES = {
    "contar": contar,
    "sumar": sumar,
    "promedio": promedio,
    "minimo": minimo,
    "maximo": maximo,

    "agrupar_contar": agrupar_contar,
    "agrupar_sumar": agrupar_sumar,
    "agrupar_promedio": agrupar_promedio,
    "agrupar_maximo": agrupar_maximo,
}