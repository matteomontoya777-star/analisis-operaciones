from extras.codigo.operaciones.basicas import (
    contar,
    sumar,
    promedio,
    minimo,
    maximo
)

from extras.codigo.operaciones.agrupaciones import (
    agrupar_contar,
    agrupar_sumar,
    agrupar_promedio,
    agrupar_maximo
)

from extras.codigo.operaciones.filtros import (
    filtrar_igual,
    filtrar_diferente,
    filtrar_rango,
    filtrar_contiene
)

from extras.codigo.operaciones.negocio import (
    total_transacciones,
    clientes_unicos,
    ticket_promedio,
    tasa_reversion
)

from extras.codigo.operaciones.joins import (
    join_inner,
    join_left,
    join_right,
    join_outer
)

OPERACIONES = {

    # Básicas
    "contar": contar,
    "sumar": sumar,
    "promedio": promedio,
    "minimo": minimo,
    "maximo": maximo,

    # Agrupaciones
    "agrupar_contar": agrupar_contar,
    "agrupar_sumar": agrupar_sumar,
    "agrupar_promedio": agrupar_promedio,
    "agrupar_maximo": agrupar_maximo,

    # Filtros
    "filtrar_igual": filtrar_igual,
    "filtrar_diferente": filtrar_diferente,
    "filtrar_rango": filtrar_rango,
    "filtrar_contiene": filtrar_contiene,

    # Negocio
    "total_transacciones": total_transacciones,
    "clientes_unicos": clientes_unicos,
    "ticket_promedio": ticket_promedio,
    "tasa_reversion": tasa_reversion,

    # Joins
    "join_inner": join_inner,
    "join_left": join_left,
    "join_right": join_right,
    "join_outer": join_outer,
}