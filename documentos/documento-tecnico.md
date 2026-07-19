# Documento Técnico

# Objetivo del Proyecto

Desarrollar una solución capaz de descubrir automáticamente la estructura lógica de un conjunto de archivos de datos sin conocimiento previo del modelo.

El objetivo final es construir un modelo de datos que permita identificar:

- Entidades.
- Posibles llaves primarias.
- Relaciones entre entidades.
- Llaves foráneas.
- Base para procesos ETL, indicadores y visualización de datos.

## Sprint 1 - Preparación del proyecto

### Objetivo
Analizar automáticamente cada archivo de entrada y construir un perfil técnico de las entidades sin depender del conocimiento del negocio.

Este proceso evita que los siguientes módulos tengan que inspeccionar nuevamente los archivos originales.

### Entradas
dato/entrada/

Actualmente soporta:
- CSV
- TXT delimitado
- JSON
- XLS
- XLSX

### Actividades realizadas

Para cada archivo se ejecutan automáticamente las siguientes tareas:

- Carga del archivo.
- Identificación del tipo de formato.
- Conteo de registros.
- Conteo de columnas.
- Identificación de tipos de datos.
- Detección de valores nulos.
- Detección de registros duplicados.
- Estadísticas descriptivas.
- Detección de posibles llaves primarias.
- Registro de todas las columnas con su tipo de dato.

### Detección de posibles llaves

Una columna es considerada candidata a llave primaria cuando cumple simultáneamente:

- No contiene valores nulos.
- Todos sus valores son únicos.

Estas columnas representan posibles identificadores de la entidad y posteriormente serán utilizadas para descubrir relaciones con otras tablas.

### Salida

El perfilador genera el archivo:

reportes/01_perfil_entidades.json

Este archivo contiene, para cada entidad:

- Información general.
- Ruta del archivo original.
- Posibles llaves.
- Catálogo completo de columnas.
- Tipos de datos.

### Estado

✅ Completado

## 2. Auditoría de Datos

### Objetivo

Descubrir automáticamente las relaciones existentes entre las entidades analizadas durante el Sprint 1.

El algoritmo identifica qué columnas representan el mismo dato de negocio aun cuando tengan nombres diferentes.

### Estrategia utilizada

El proceso comienza leyendo el archivo generado por el Sprint 1.

Posteriormente carga los archivos originales y realiza comparaciones entre todas las entidades.

Si existen tres archivos, las comparaciones realizadas son:

- Archivo 1 ↔ Archivo 2
- Archivo 1 ↔ Archivo 3
- Archivo 2 ↔ Archivo 3

Cada pareja de entidades se analiza una única vez.

### Algoritmo de descubrimiento

Para cada pareja de entidades:

1. Se toman únicamente las posibles llaves de la tabla origen.
2. Cada llave se compara contra todas las columnas de la tabla destino.
3. Solo se comparan columnas con categorías de datos compatibles (texto, numérico, fecha o booleano).
4. Los valores son normalizados para eliminar diferencias de formato.
5. Se comparan los conjuntos de valores.
6. Si existe intersección, se registra una relación.
7. Las relaciones duplicadas son eliminadas.

Este enfoque permite identificar llaves foráneas aunque no sean únicas dentro de la tabla hija.

### Clasificación de relaciones

El descubridor clasifica automáticamente el tipo de relación encontrada.

Los posibles resultados son:

- Coincidencia exacta.
- Origen subconjunto del destino.
- Destino subconjunto del origen.
- Coincidencia parcial.

Esta clasificación proporciona información útil para la construcción posterior del modelo de datos.

### Salida

El Sprint 2 genera automáticamente:

reportes/02_relaciones.json

Este archivo contiene exclusivamente las relaciones encontradas, evitando almacenar comparaciones sin resultado.

## 3. Constructor del Modelo de Datos

### Objetivo

Construir automáticamente un modelo lógico de datos utilizando únicamente la información generada por los dos sprints anteriores.

Las entradas serán:

- 01_perfil_entidades.json
- 02_relaciones.json

No será necesario volver a analizar los archivos originales.

### Resultado esperado

El constructor deberá generar automáticamente:

- Entidades.
- Llaves primarias.
- Llaves foráneas.
- Relaciones entre entidades.
- Cardinalidades.
- Modelo lógico de datos.

El resultado será almacenado en:

reportes/03_modelo_datos.json

## 4. ETL

Una vez construido el modelo de datos será posible diseñar procesos ETL utilizando las relaciones descubiertas automáticamente.

Las transformaciones podrán apoyarse en:

- Llaves primarias.
- Llaves foráneas.
- Dependencias entre entidades.
- Integridad referencial.

## 5. KPIs

Con el modelo consolidado será posible construir indicadores de negocio utilizando información integrada entre múltiples entidades.

## 6. Dashboard

El modelo generado permitirá alimentar dashboards sin necesidad de definir manualmente las relaciones entre tablas.

## 7. Hallazgos

Durante el desarrollo del proyecto se identificaron varios aspectos importantes:

- La detección de llaves primarias no es suficiente para descubrir relaciones.
- Las llaves foráneas normalmente contienen valores repetidos.
- Comparar únicamente llaves candidatas entre sí produce falsos negativos.
- Registrar el catálogo completo de columnas permite detectar relaciones reales.
- La normalización de valores antes de compararlos reduce diferencias provocadas por formatos distintos.

## 8. Conclusiones Técnicas

La solución desarrollada implementa una arquitectura incremental donde cada sprint añade una nueva capacidad al sistema.

El Sprint 1 identifica y documenta la estructura de cada entidad.

El Sprint 2 descubre automáticamente las relaciones existentes entre las entidades utilizando análisis basado en datos y no en nombres de columnas.

Con ambos artefactos es posible construir en el Sprint 3 un modelo lógico de datos de forma completamente automática, estableciendo la base para procesos ETL, generación de indicadores y construcción de dashboards.