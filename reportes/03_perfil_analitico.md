# Perfil Analítico del Modelo de Datos

---

**Versión:** 2.0
**Fecha de análisis:** 2026-07-19 00:00:14

## Resumen del modelo

- Entidades: 3
- Total de columnas: 83

---

# Entidad: clientes_productos

**Archivo:** clientes_productos.csv
**Filas:** 700
**Columnas:** 30

## Diccionario Analítico

| Columna | Tipo | Categoría | Relación | Uso recomendado |
|----------|------|-----------|-----------|-----------------|
| company_id | str | Identificador | ✅ Sí | Relacionar entidades |
| company_doc_type | str | Dimensión | ❌ No | Agrupar información |
| company_doc_number | int64 | Identificador | ✅ Sí | Relacionar entidades |
| branch_id | str | Dimensión | ❌ No | Agrupar información |
| merchant_ref | str | Identificador | ✅ Sí | Relacionar entidades |
| branch_name | str | Atributo | ❌ No | Información descriptiva |
| product_category | str | Dimensión | ❌ No | Agrupar información |
| product_name | str | Atributo | ❌ No | Información descriptiva |
| concept_code | str | Identificador | ❌ No | Relacionar entidades |
| service_code | str | Dimensión | ❌ No | Agrupar información |
| contract_id | str | Identificador | ❌ No | Relacionar entidades |
| product_enrollment_date | str | Tiempo | ❌ No | Análisis temporal |
| bank_holder_doc_type | str | Dimensión | ❌ No | Agrupar información |
| bank_holder_doc_number | int64 | Identificador | ❌ No | Relacionar entidades |
| bank_holder_name | str | Atributo | ❌ No | Información descriptiva |
| bank_name | str | Atributo | ❌ No | Información descriptiva |
| bank_account_type | str | Dimensión | ❌ No | Agrupar información |
| bank_account_number | int64 | Identificador | ❌ No | Relacionar entidades |
| bank_account_validated | str | Estado | ❌ No | Filtro o segmentación |
| trx_min_limit | int64 | Métrica | ❌ No | Indicador / KPI |
| trx_max_limit | int64 | Métrica | ❌ No | Indicador / KPI |
| fixed_fee_value | int64 | Métrica | ❌ No | Indicador / KPI |
| commission_percent | float64 | Métrica | ❌ No | Indicador / KPI |
| min_commission_value | int64 | Métrica | ❌ No | Indicador / KPI |
| max_commission_value | int64 | Métrica | ❌ No | Indicador / KPI |
| redemp_mix_limit | int64 | Métrica | ❌ No | Indicador / KPI |
| redemp_max_limit | int64 | Métrica | ❌ No | Indicador / KPI |
| redemp_days_limit | int64 | Métrica | ❌ No | Indicador / KPI |
| has_credit_button | str | Estado | ❌ No | Filtro o segmentación |
| last_update | str | Atributo | ❌ No | Información descriptiva |


## Resumen Analítico

- Métricas: 9
- Dimensiones: 6
- Campos temporales: 1
- Identificadores: 7
- Estados: 2
- Atributos: 5


### Distribución Analítica

- Métricas: 9
- Dimensiones: 6
- Campos temporales: 1
- Identificadores: 7
- Estados: 2
- Atributos: 5
- Relaciones detectadas: 7

---

## Potencial Analítico

✓ Construcción de indicadores (9 métricas)
✓ Segmentación mediante 6 dimensiones
✓ Análisis temporal
✓ Integración con otras entidades (3 columnas relacionadas)
✓ Construcción de KPIs financieros

---
---

# Entidad: tickets_usuarios

**Archivo:** tickets_usuarios.json
**Filas:** 600
**Columnas:** 27

## Diccionario Analítico

| Columna | Tipo | Categoría | Relación | Uso recomendado |
|----------|------|-----------|-----------|-----------------|
| ticket_id | str | Identificador | ❌ No | Relacionar entidades |
| created_date | str | Tiempo | ❌ No | Análisis temporal |
| created_timestamp | str | Tiempo | ❌ No | Análisis temporal |
| updated_date | str | Tiempo | ❌ No | Análisis temporal |
| updated_timestamp | str | Tiempo | ❌ No | Análisis temporal |
| closed_date | str | Tiempo | ❌ No | Análisis temporal |
| closed_timestamp | str | Tiempo | ❌ No | Análisis temporal |
| ticket_status | str | Estado | ❌ No | Filtro o segmentación |
| agent_id | str | Identificador | ❌ No | Relacionar entidades |
| ticket_type | str | Dimensión | ❌ No | Agrupar información |
| form_label | str | Atributo | ❌ No | Información descriptiva |
| form_id | str | Identificador | ❌ No | Relacionar entidades |
| form_details | object | Atributo | ❌ No | Información descriptiva |
| team_id | str | Dimensión | ❌ No | Agrupar información |
| issue_id | str | Identificador | ❌ No | Relacionar entidades |
| client_doc_number | int64 | Identificador | ✅ Sí | Relacionar entidades |
| incident_type | str | Dimensión | ❌ No | Agrupar información |
| incident_value | float64 | Métrica | ❌ No | Indicador / KPI |
| satisfaction_score | float64 | Métrica | ❌ No | Indicador / KPI |
| tags | object | Atributo | ❌ No | Información descriptiva |
| contact_channel | str | Dimensión | ❌ No | Agrupar información |
| callcenter_ref | str | Identificador | ❌ No | Relacionar entidades |
| merged_flag | bool | Estado | ❌ No | Filtro o segmentación |
| managed_by | str | Atributo | ❌ No | Información descriptiva |
| year | int64 | Tiempo | ❌ No | Análisis temporal |
| month | int64 | Tiempo | ❌ No | Análisis temporal |
| day | int64 | Tiempo | ❌ No | Análisis temporal |


## Resumen Analítico

- Métricas: 2
- Dimensiones: 4
- Campos temporales: 9
- Identificadores: 6
- Estados: 2
- Atributos: 4


### Distribución Analítica

- Métricas: 11
- Dimensiones: 10
- Campos temporales: 10
- Identificadores: 13
- Estados: 4
- Atributos: 9
- Relaciones detectadas: 7

---

## Potencial Analítico

✓ Construcción de indicadores (2 métricas)
✓ Segmentación mediante 4 dimensiones
✓ Análisis temporal
✓ Integración con otras entidades (1 columnas relacionadas)

---
---

# Entidad: transacciones

**Archivo:** transacciones.txt
**Filas:** 800
**Columnas:** 26

## Diccionario Analítico

| Columna | Tipo | Categoría | Relación | Uso recomendado |
|----------|------|-----------|-----------|-----------------|
| posting_day | int64 | Tiempo | ❌ No | Análisis temporal |
| posting_date | str | Tiempo | ❌ No | Análisis temporal |
| transaction_day | int64 | Tiempo | ❌ No | Análisis temporal |
| client_ref_id | str | Identificador | ✅ Sí | Relacionar entidades |
| product_number | str | Dimensión | ❌ No | Agrupar información |
| client_doc_type | str | Dimensión | ❌ No | Agrupar información |
| client_doc_number | int64 | Identificador | ✅ Sí | Relacionar entidades |
| client_phone | int64 | Atributo | ❌ No | Información descriptiva |
| transaction_id | str | Identificador | ❌ No | Relacionar entidades |
| concept_code | str | Identificador | ❌ No | Relacionar entidades |
| service_code | str | Dimensión | ❌ No | Agrupar información |
| service_description | str | Dimensión | ❌ No | Agrupar información |
| transaction_type | str | Dimensión | ❌ No | Agrupar información |
| transaction_value | float64 | Métrica | ❌ No | Indicador / KPI |
| transaction_fee | float64 | Métrica | ❌ No | Indicador / KPI |
| transaction_tax | float64 | Métrica | ❌ No | Indicador / KPI |
| counterpart_account | int64 | Identificador | ❌ No | Relacionar entidades |
| provider_code | str | Dimensión | ❌ No | Agrupar información |
| merchant_ref | str | Identificador | ✅ Sí | Relacionar entidades |
| credit_note | str | Atributo | ❌ No | Información descriptiva |
| transaction_info | str | Atributo | ❌ No | Información descriptiva |
| transaction_origin_details | str | Atributo | ❌ No | Información descriptiva |
| tracking_code | str | Identificador | ❌ No | Relacionar entidades |
| reference_4 | str | Identificador | ❌ No | Relacionar entidades |
| network_point | str | Atributo | ❌ No | Información descriptiva |
| reversal_flag | int64 | Estado | ❌ No | Filtro o segmentación |


## Resumen Analítico

- Métricas: 3
- Dimensiones: 6
- Campos temporales: 3
- Identificadores: 8
- Estados: 1
- Atributos: 5


### Distribución Analítica

- Métricas: 14
- Dimensiones: 16
- Campos temporales: 13
- Identificadores: 21
- Estados: 5
- Atributos: 14
- Relaciones detectadas: 7

---

## Potencial Analítico

✓ Construcción de indicadores (3 métricas)
✓ Segmentación mediante 6 dimensiones
✓ Análisis temporal
✓ Integración con otras entidades (3 columnas relacionadas)
✓ Construcción de KPIs financieros

---