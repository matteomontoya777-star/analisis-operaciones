EXCEPCIONES = {
    "provider_code": ("Dimensión", "Agrupar información"),
    "service_code": ("Dimensión", "Agrupar información"),
    "product_number": ("Dimensión", "Agrupar información"),
    "branch_id": ("Dimensión", "Agrupar información"),
    "team_id": ("Dimensión", "Agrupar información"),
    "bank_account_validated": ("Estado", "Filtro o segmentación"),
    "reference_4": ("Identificador", "Relacionar entidades"),
}

def clasificar_columna(nombre_columna: str, dtype: str):

    nombre = nombre_columna.lower()

    # ---------------------------------------
    # EXCEPCIONES DEL MODELO
    # ---------------------------------------

    if nombre in EXCEPCIONES:
        return EXCEPCIONES[nombre]

    tokens = nombre.split("_")

    # ---------------------------------------
    # TIEMPO
    # ---------------------------------------

    if any(token in tokens for token in [
        "date",
        "timestamp",
        "year",
        "month"
    ]):
        return "Tiempo", "Análisis temporal"

    if nombre.endswith("_day") or nombre == "day":
        return "Tiempo", "Análisis temporal"

    # ---------------------------------------
    # ESTADOS
    # ---------------------------------------

    if (
        "status" in tokens
        or "flag" in tokens
        or "validated" in tokens
        or nombre.startswith("has_")
        or nombre.startswith("is_")
    ):
        return "Estado", "Filtro o segmentación"

    # ---------------------------------------
    # MÉTRICAS
    # ---------------------------------------

    if any(palabra in nombre for palabra in [
        "value",
        "amount",
        "fee",
        "tax",
        "commission",
        "percent",
        "limit",
        "score"
    ]):
        return "Métrica", "Indicador / KPI"

    # ---------------------------------------
    # IDENTIFICADORES
    # ---------------------------------------

    if any(palabra in nombre for palabra in [
        "_id",
        "_ref",
        "_code",
        "_number"
    ]):
        return "Identificador", "Relacionar entidades"

    if nombre.endswith("account"):
        return "Identificador", "Relacionar entidades"

    # ---------------------------------------
    # ATRIBUTOS
    # ---------------------------------------

    if any(palabra in nombre for palabra in [
        "phone",
        "name",
        "details",
        "info",
        "note",
        "label",
        "tags",
        "managed_by",
        "origin"
    ]):
        return "Atributo", "Información descriptiva"

    # ---------------------------------------
    # DIMENSIONES
    # ---------------------------------------

    if any(palabra in nombre for palabra in [
        "type",
        "category",
        "channel",
        "provider",
        "product",
        "service",
        "branch",
        "bank",
        "team"
    ]):
        return "Dimensión", "Agrupar información"

    # ---------------------------------------
    # RESPALDO POR TIPO DE DATO
    # ---------------------------------------

    if dtype in ("int64", "float64"):
        return "Métrica", "Posible indicador"

    return "Atributo", "Información descriptiva"