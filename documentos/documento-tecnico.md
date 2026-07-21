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

Es importante señalar que esta clasificación automática es una heurística de apoyo, no un mecanismo infalible: su objetivo es acelerar la comprensión inicial del modelo y reducir el tiempo de inspección manual, no reemplazar el criterio de negocio. En un desarrollo empresarial real, esta clasificación se reforzaría con validación humana o con un modelo de lenguaje entrenado específicamente para esta tarea.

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

Posteriormente las tablas fueron incorporadas al modelo de Power BI, quedando `clientes_productos` como tabla de dimensión (catálogo de clientes y productos) y `tickets_usuarios` / `transacciones` como tablas de hechos, ambas conectadas únicamente a la dimensión — un esquema en estrella, sin relaciones directas entre las dos tablas de hechos.

## Medidas DAX construidas

Sobre el modelo se construyeron las siguientes medidas, agrupadas por tabla:

**Sobre `transacciones`:**
- Total Transacciones
- Valor Total Transaccionado
- Valor Promedio Transacción
- Total Comisiones
- Total Impuestos
- Transacciones Reversadas
- Tasa Reversión %

**Sobre `tickets_usuarios`:**
- Total Tickets
- Tiempo Promedio Resolución (días)
- Satisfacción Promedio

## Visuales del tablero

El tablero se organizó en tres franjas:

1. **Franja superior — tarjetas de KPI**: Total Transacciones, Valor Total Transaccionado, Tasa Reversión %, Satisfacción Promedio, Tiempo Promedio Resolución (días). Acompañadas de un segmentador de rango de fechas (`posting_date`) y segmentadores de `product_category` y `transaction_type`.
2. **Franja media — tendencias y segmentación**: gráfico de línea de Valor Total Transaccionado por Año/Trimestre/Mes, gráfico de Total Tickets por Mes, gráfico de barras de Total Tickets por `contact_channel`, gráfico de barras de Valor Total Transaccionado por `product_category`.
3. **Franja inferior — hallazgo cruzado por sucursal**: gráfico de barras de Tasa Reversión % por `branch_name` con formato condicional (resalta en rojo la sucursal con mayor tasa de reversión), y una tabla resumen por sucursal con Total Transacciones, Valor Total Transaccionado y Total Tickets.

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
| Tasa de Reversión % | Porcentaje de transacciones reversadas sobre el total | transacciones | reversal_flag |
| Clientes Registrados | Número de clientes únicos | clientes_productos | company_id |
| Productos Registrados | Número de productos asociados a clientes | clientes_productos | product_name |
| Tickets Registrados | Cantidad de tickets generados | tickets_usuarios | ticket_id |
| Tiempo Promedio de Resolución | Días promedio entre apertura y cierre de un ticket | tickets_usuarios | created_date / closed_date |
| Índice Promedio de Satisfacción | Promedio del puntaje de satisfacción | tickets_usuarios | satisfaction_score |

---

## Justificación de los indicadores seleccionados

La selección de indicadores no fue arbitraria: se apoyó directamente en el perfil analítico generado por Python (`03_perfil_analitico.md`/`.xlsx`), que clasificó automáticamente cada columna en categorías funcionales (Métrica, Dimensión, Tiempo, Identificador, Estado, Atributo). A partir de esa clasificación se priorizaron indicadores que cumplen tres criterios:

1. **Relevancia para el objetivo del ejercicio**: el enunciado pide visibilidad sobre el proceso transaccional y la identificación de cuellos de botella. Por eso los indicadores centrales no son solo de volumen (Total Transacciones, Valor Total Transaccionado), sino de **calidad del proceso** (Tasa de Reversión %, Tiempo Promedio de Resolución), que son los que realmente permiten detectar un problema operativo, no solo describir actividad.
2. **Columnas con clasificación "Métrica" confirmada por el perfil analítico**: campos como `transaction_value`, `transaction_fee`, `transaction_tax`, `incident_value` y `satisfaction_score` fueron identificados automáticamente como candidatos a indicador numérico, lo que valida que son aptos para una medida DAX sin necesidad de transformación adicional.
3. **Disponibilidad de columnas de tiempo reales**: la existencia de `posting_date` en transacciones y `created_date`/`closed_date` en tickets permitió construir tanto la serie temporal mensual/trimestral que pide el enunciado, como el cálculo del tiempo de resolución, que depende directamente de tener dos marcas de tiempo confiables para el mismo evento.

Se descartaron como indicadores principales columnas clasificadas como "Atributo" (por ejemplo `bank_holder_name`, `transaction_info`) por no aportar valor cuantitativo, y se reservaron las columnas clasificadas como "Dimensión" (`product_category`, `branch_name`, `contact_channel`, `transaction_type`) exclusivamente para segmentación, no para cálculo.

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
- Sucursal
- Fecha
- Año
- Mes
- Día

Estas dimensiones permitirán construir visualizaciones dinámicas mediante filtros y segmentadores en Power BI.

---

# 8. Decisiones de Modelado

Aunque el análisis automático identificó cuatro relaciones posibles entre las entidades, no todas fueron utilizadas como relaciones activas dentro del modelo de Power BI.

Power BI solo permite una relación activa entre el mismo par de tablas a la vez; mantener varias rutas activas entre las mismas entidades genera ambigüedad durante la propagación de filtros y afecta el comportamiento de las medidas DAX.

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

Estas dos relaciones no se eliminaron del modelo: se conservan como relaciones inactivas, disponibles para activarse puntualmente mediante `USERELATIONSHIP()` en una medida específica si en el futuro se necesitara analizar la relación cliente-transacción usando `merchant_ref` en vez de `company_id`. Esta decisión mantiene un modelo sencillo, evita rutas ambiguas de filtrado y conserva el conocimiento obtenido durante el análisis automatizado realizado en Python.

---

# 9. Hallazgos e Insights Relevantes

Con el modelo y las medidas ya construidas, se identificaron los siguientes hallazgos a partir de los datos:

1. **La tasa de reversión no es uniforme entre sucursales.** Mientras la tasa de reversión general del proceso es de 28,13%, **Sucursal Occidente** presenta una tasa de 34,0%, la más alta de las cinco sucursales y con una diferencia clara frente a la segunda más alta (Sucursal Sur, 29,1%). El resto se ubica entre 24,6% y 27,7%. Esto sugiere que el problema de reversiones no es un fenómeno generalizado del proceso, sino que se concentra de forma desproporcionada en una sucursal específica — un punto concreto de intervención en vez de una mejora genérica a todo el proceso.
2. **El tiempo de resolución de tickets (10,17 días en promedio) es un indicador que amerita seguimiento**, especialmente si se compara contra un SLA objetivo de la organización (dato que no está disponible en las fuentes analizadas, pero que se recomienda incorporar como referencia en una siguiente iteración del tablero).
3. **La satisfacción promedio (3,37) se sitúa en un rango medio**, ni claramente positivo ni claramente negativo, lo que indica oportunidad de mejora sin ser una señal de crisis inmediata en la experiencia del cliente.
4. **El volumen transaccional muestra variabilidad mes a mes** (visible en el gráfico de tendencia), sin una tendencia de crecimiento sostenido claro en el periodo analizado — esto debe interpretarse junto con el contexto de negocio (estacionalidad esperada del sector, campañas comerciales, etc.) antes de sacar conclusiones definitivas.

---

# 10. Estado Actual del Proyecto

## Python

- ✅ Perfilado automático de entidades.
- ✅ Descubrimiento automático de relaciones.
- ✅ Perfil analítico automático del modelo.
- ✅ Generación de documentación técnica en Markdown.
- ✅ Generación automática del diccionario analítico en Excel.

## Power BI

- ✅ Importación de las tres fuentes de datos.
- ✅ Limpieza y validación mediante Power Query.
- ✅ Construcción del modelo de datos (esquema en estrella).
- ✅ Configuración de relaciones principales.
- ✅ Desarrollo de medidas DAX.
- ✅ Construcción del dashboard (KPIs, tendencias, segmentaciones, formato condicional).
- ✅ Identificación de hallazgos relevantes.
- ✅ Ajustes finales de legibilidad y presentación visual (ver sección 11).

## Documentación

- ✅ Documento técnico (este documento).
- ✅ Documento de conclusiones (informe-final)

---