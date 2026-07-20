# Sprint 03 - Perfil Analítico

## Objetivo

Construir un módulo en Python que analice automáticamente el archivo
`01_perfil_entidades.json` y genere un perfil analítico del conjunto de datos.

Este documento servirá como base para diseñar el dashboard en Power BI antes de crear medidas DAX o visualizaciones.

---

# Entrada

reportes/01_perfil_entidades.json

---

# Salida

reportes/03_perfil_analitico.md

---

# Alcance

El módulo deberá:

1. Leer el perfil de entidades generado previamente.
2. Analizar cada tabla.
3. Clasificar automáticamente las columnas.
4. Generar un diccionario analítico.
5. Identificar métricas, dimensiones y campos temporales.
6. Sugerir posibles KPIs.
7. Sugerir visualizaciones recomendadas.
8. Generar un resumen general del modelo.

---

# Categorías analíticas

Las columnas serán clasificadas en:

- Métrica
- Dimensión
- Tiempo
- Identificador
- Estado
- Atributo

---

# Resultado esperado

Generar un documento Markdown legible que permita responder preguntas como:

- ¿Qué información contiene cada tabla?
- ¿Qué métricas pueden calcularse?
- ¿Qué dimensiones existen para analizar los datos?
- ¿Qué filtros son recomendables?
- ¿Qué visualizaciones tienen sentido?
- ¿Qué KPIs pueden construirse?

---

# Beneficio

Este documento será el puente entre el análisis realizado en Python y la construcción del dashboard en Power BI.

En lugar de diseñar el dashboard manualmente, las decisiones estarán respaldadas por un análisis automático de la estructura de los datos.

---

# Flujo del proyecto

Archivos originales
        │
        ▼
01_perfil_entidades.json
        │
        ▼
02_relaciones.json
        │
        ▼
03_perfil_analitico.md
        │
        ▼
Diseño del Dashboard
        │
        ▼
Power BI