# Documento Técnico

# Análisis de Operaciones - Prueba Técnica

## 1. Objetivo del Proyecto

Desarrollar una solución que permita integrar información proveniente de múltiples fuentes de datos, identificar automáticamente las relaciones existentes entre ellas y construir un modelo de datos optimizado para su análisis en Power BI.

La solución combina un proceso de análisis automatizado desarrollado en Python con la construcción de un modelo analítico en Power BI para generar indicadores y visualizaciones de negocio.

---

# 2. Arquitectura de la Solución

La solución está compuesta por dos etapas principales.

## Etapa 1. Preparación y análisis de datos (Python)

Esta etapa automatiza el análisis de los archivos de entrada para identificar su estructura, descubrir las relaciones existentes entre las entidades y construir un perfil analítico del modelo de datos.

Artefactos generados:

- reportes/01_perfil_entidades.json
- reportes/02_relaciones.json
- reportes/03_perfil_analitico.md
- reportes/03_perfil_analitico.xlsx

---

## Etapa 2. Modelado y visualización (Power BI)

Una vez identificadas las entidades, sus relaciones y su potencial analítico, la información es cargada en Power BI para construir un modelo de datos, desarrollar indicadores y crear el dashboard solicitado.

---

# 3. Perfilado Automático de Entidades

## Objetivo

Analizar automáticamente cada archivo de entrada para obtener un perfil técnico de sus entidades.

Este proceso evita realizar inspecciones manuales sobre cada archivo y genera información estructurada que será utilizada durante el modelado de datos.

---

## Archivos de entrada

Actualmente el proceso soporta:

- CSV
- TXT delimitado
- JSON

---

## Actividades realizadas

Para cada archivo se ejecutan automáticamente las siguientes tareas:

- Identificación del formato.
- Lectura del archivo.
- Conteo de registros.
- Conteo de columnas.
- Identificación de tipos de datos.
- Detección de valores nulos.
- Detección de registros duplicados.
- Estadísticas descriptivas.
- Identificación de posibles llaves primarias.
- Registro completo del catálogo de columnas.

---

## Identificación de llaves primarias

Una columna es considerada candidata a llave primaria cuando cumple simultáneamente:

- No contiene valores nulos.
- Todos sus valores son únicos.

Estas columnas se utilizan posteriormente durante el proceso de descubrimiento automático de relaciones.

---

## Salida

El proceso genera el archivo:

```
reportes/01_perfil_entidades.json
```

El archivo contiene:

- Información general de cada entidad.
- Ruta del archivo original.
- Posibles llaves primarias.
- Catálogo completo de columnas.
- Tipos de datos detectados.

---

# 4. Descubrimiento Automático de Relaciones

## Objetivo

Descubrir automáticamente las relaciones existentes entre las entidades analizadas sin depender del nombre de las columnas.

---

## Estrategia utilizada

El proceso utiliza el perfil generado durante la etapa anterior para identificar las posibles llaves primarias.

Posteriormente compara dichas llaves contra todas las columnas compatibles de las demás entidades.

De esta forma es posible descubrir relaciones aun cuando las columnas tengan nombres completamente diferentes.

---

## Algoritmo

Para cada pareja de entidades se realiza el siguiente procedimiento:

1. Selección de las posibles llaves primarias.
2. Comparación con todas las columnas compatibles.
3. Normalización de valores.
4. Comparación entre conjuntos de datos.
5. Clasificación de la relación encontrada.
6. Eliminación de relaciones duplicadas.

---

## Relaciones encontradas

El análisis identificó cuatro relaciones entre las entidades.

| Tabla Padre | Columna | Tabla Hija | Columna |
|-------------|---------|------------|---------|
| clientes_productos | company_doc_number | tickets_usuarios | client_doc_number |
| clientes_productos | company_id | transacciones | client_ref_id |
| clientes_productos | company_doc_number | transacciones | client_doc_number |
| clientes_productos | merchant_ref | transacciones | merchant_ref |

---

## Salida

El proceso genera:

```
reportes/02_relaciones.json
```

Este archivo contiene únicamente las relaciones válidas encontradas durante el análisis.

---

# 5. Interpretación Analítica del Modelo de Datos

## Objetivo

Una vez identificadas las entidades y sus relaciones, se desarrolló un proceso adicional de análisis cuyo propósito es transformar la información técnica del modelo en un perfil orientado al análisis de negocio.

Esta etapa permite comprender rápidamente el potencial analítico de cada entidad antes de construir el modelo en Power BI, reduciendo el esfuerzo de interpretación manual y facilitando la definición de indicadores.

---

## Información utilizada

El proceso utiliza como entrada la información generada durante las etapas anteriores.

Archivos utilizados:

```
reportes/01_perfil_entidades.json
reportes/02_relaciones.json
```

---

## Análisis realizado

Para cada entidad se realiza automáticamente el siguiente análisis:

- Clasificación funcional de cada columna.
- Identificación del tipo de dato.
- Detección de columnas que participan en relaciones.
- Asignación del uso analítico recomendado.
- Generación de un diccionario analítico.
- Cálculo del resumen analítico por entidad.
- Evaluación del potencial analítico de cada entidad.

Las columnas son clasificadas automáticamente en las siguientes categorías:

- Métrica
- Dimensión
- Identificador
- Tiempo
- Estado
- Atributo

La clasificación se realiza mediante reglas determinísticas construidas a partir del nombre de la columna y su tipo de dato, permitiendo interpretar automáticamente el modelo sin intervención manual.

---

## Reportes generados

Como resultado del análisis se generan dos reportes complementarios.

### Reporte técnico

```
reportes/03_perfil_analitico.md
```

Incluye:

- Resumen general del modelo.
- Diccionario analítico por entidad.
- Clasificación funcional de columnas.
- Participación en relaciones.
- Uso recomendado de cada atributo.
- Resumen analítico por entidad.
- Potencial analítico.

---

### Reporte en Excel

```
reportes/03_perfil_analitico.xlsx
```

Incluye:

- Hoja de resumen del modelo.
- Una hoja independiente para cada entidad.
- Diccionario analítico organizado en formato tabular.

Este formato facilita la revisión, exploración y validación del modelo durante el desarrollo de Power BI.

---

## Beneficios

El perfil analítico aporta varias ventajas durante el desarrollo del proyecto:

- Reduce significativamente el tiempo necesario para comprender el modelo de datos.
- Centraliza la documentación técnica y analítica.
- Facilita la identificación de métricas, dimensiones e identificadores.
- Permite validar automáticamente las relaciones detectadas.
- Sirve como apoyo para el diseño del modelo semántico.
- Facilita la construcción posterior de medidas DAX e indicadores de negocio.

---

# 6. Construcción del Modelo en Power BI

Una vez identificado el perfil analítico del modelo mediante Python, se inició la construcción del modelo de datos en Power BI.

Las tres fuentes de datos fueron cargadas mediante Power Query:

- clientes_productos.csv
- tickets_usuarios.json
- transacciones.txt

Durante la importación se verificaron:

- Tipos de datos.
- Encabezados.
- Integridad de las columnas.
- Conversión automática de fechas.
- Conversión de valores numéricos.

Posteriormente las tablas fueron incorporadas al modelo de Power BI.

---

# 7. Definición de Indicadores de Negocio

## Objetivo

Antes de construir el dashboard se definió un catálogo de indicadores de negocio utilizando la información obtenida durante el perfil analítico del modelo.

Esta etapa permitió identificar qué columnas podían utilizarse como métricas, cuáles servirían para segmentar la información y cuáles serían empleadas como filtros dentro del modelo de Power BI.

---

## Indicadores definidos

| Indicador | Descripción | Tabla | Campo |
|-----------|-------------|-------|-------|
| Valor Total Transaccionado | Suma del valor de todas las transacciones | transacciones | transaction_value |
| Número de Transacciones | Cantidad total de transacciones registradas | transacciones | transaction_id |
| Comisión Total | Suma de las comisiones cobradas | transacciones | transaction_fee |
| Impuestos Totales | Suma de los impuestos cobrados | transacciones | transaction_tax |
| Ticket Promedio | Promedio del valor de las transacciones | transacciones | transaction_value |
| Clientes Registrados | Número de clientes únicos | clientes_productos | company_id |
| Productos Registrados | Número de productos asociados a clientes | clientes_productos | product_name |
| Tickets Registrados | Cantidad de tickets generados | tickets_usuarios | ticket_id |
| Índice Promedio de Satisfacción | Promedio del puntaje de satisfacción | tickets_usuarios | satisfaction_score |

---

## Dimensiones de análisis

Las métricas podrán analizarse utilizando las siguientes dimensiones:

- Cliente
- Producto
- Categoría de producto
- Servicio
- Tipo de transacción
- Estado del ticket
- Canal de contacto
- Equipo de atención
- Fecha
- Año
- Mes
- Día

Estas dimensiones permitirán construir visualizaciones dinámicas mediante filtros y segmentadores en Power BI.

---

## Resultado esperado

El conjunto de indicadores definidos constituye la base para el desarrollo del dashboard y será implementado mediante medidas DAX durante la siguiente etapa del proyecto.

# 8. Decisiones de Modelado

Aunque el análisis automático identificó cuatro relaciones posibles entre las entidades, no todas fueron utilizadas como relaciones activas dentro del modelo de Power BI.

Power BI permite múltiples relaciones entre tablas; sin embargo, mantener varias rutas activas entre las mismas entidades puede generar ambigüedad durante la propagación de filtros y afectar el comportamiento de las medidas DAX.

Por esta razón se seleccionaron únicamente las relaciones que representan la clave principal de negocio y permiten construir un modelo más simple y consistente.

## Relaciones activas

| Tabla Padre | Columna | Tabla Hija | Columna |
|-------------|---------|------------|---------|
| clientes_productos | company_id | transacciones | client_ref_id |
| clientes_productos | company_doc_number | tickets_usuarios | client_doc_number |

## Relaciones detectadas pero no utilizadas como activas

| Tabla Padre | Columna | Tabla Hija | Columna |
|-------------|---------|------------|---------|
| clientes_productos | company_doc_number | transacciones | client_doc_number |
| clientes_productos | merchant_ref | transacciones | merchant_ref |

Esta decisión mantiene un modelo sencillo, evita rutas ambiguas de filtrado y conserva el conocimiento obtenido durante el análisis automatizado realizado en Python.

---

# 9. Estado Actual del Proyecto

Actualmente se han completado las siguientes actividades.

## Python

- ✅ Perfilado automático de entidades.
- ✅ Descubrimiento automático de relaciones.
- ✅ Perfil analítico automático del modelo.
- ✅ Generación de documentación técnica en Markdown.
- ✅ Generación automática del diccionario analítico en Excel.

## Power BI

- ✅ Importación de las tres fuentes de datos.
- ✅ Limpieza y validación mediante Power Query.
- ✅ Construcción inicial del modelo.
- ✅ Configuración de relaciones principales.

---

# 10. Próximos Pasos

Las siguientes actividades corresponden a la fase final del proyecto.

- Construcción del modelo semántico en Power BI.
- Desarrollo de medidas DAX.
- Diseño de indicadores de negocio.
- Construcción del dashboard.
- Validación funcional de la solución.