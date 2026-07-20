# Documento Técnico

## Objetivo del Proyecto
Desarrollar un motor capaz de descubrir automáticamente la estructura lógica de un conjunto arbitrario de archivos de datos, construir un modelo semántico navegable e independiente de la cantidad de entidades y convertir dicho modelo en la base para consultas, procesos ETL, generación de indicadores y visualización de información sin conocimiento previo del dominio del negocio.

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

## Sprint 2. Auditoría de Datos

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

## Sprint 3. Constructor del Modelo Semántico

### Objetivo
Construir un modelo semántico navegable a partir de las entidades y relaciones descubiertas automáticamente, convirtiéndolo en la única fuente de conocimiento sobre la estructura de los datos. El modelo deberá ser independiente del número de archivos analizados y reutilizable por cualquier módulo posterior (consultas, ETL, KPIs, dashboards, etc.).

### Entradas
- reportes/01_perfil_entidades.json
- reportes/02_relaciones.josn

### Actividades
- Construcción automática del grafo de entidades.
- Identificación de entidades padre e hijo.
- Asociación de llaves primarias y foráneas.
- Construcción de rutas de navegación entre entidades.
- Detección de componentes aislados.
- Generación de un modelo independiente de los datos físicos.

### Salida
- reportes/03_modelo_datos.json

## 4. ETL

Los procesos ETL utilizarán el modelo semántico para identificar automáticamente las relaciones necesarias entre entidades, evitando configuraciones manuales para cada nuevo conjunto de archivos.

## 5. KPIs

Los indicadores dejarán de depender de reglas codificadas para un conjunto específico de datos. Cualquier métrica podrá calcularse recorriendo el modelo semántico y consultando únicamente las entidades involucradas.

## 6. Dashboard

Los dashboards consumirán el modelo generado automáticamente, permitiendo crear visualizaciones dinámicas sobre cualquier colección de archivos sin redefinir las relaciones entre tablas.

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