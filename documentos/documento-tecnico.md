# Documento Técnico

# Análisis de Operaciones - Prueba Técnica

## 1. Objetivo del Proyecto

Desarrollar una solución que permita integrar información proveniente de múltiples fuentes de datos, identificar automáticamente las relaciones existentes entre ellas y construir un modelo de datos optimizado para su análisis en Power BI.

La solución combina un proceso de análisis automatizado desarrollado en Python con la construcción de un modelo analítico en Power BI para generar indicadores y visualizaciones de negocio.

---

# 2. Arquitectura de la Solución

La solución está compuesta por dos etapas principales.

## Etapa 1. Preparación y análisis de datos (Python)

Esta etapa automatiza el análisis de los archivos de entrada para identificar su estructura y descubrir las relaciones existentes entre las entidades.

Artefactos generados:

- reportes/01_perfil_entidades.json
- reportes/02_relaciones.json

---

## Etapa 2. Modelado y visualización (Power BI)

Una vez identificadas las entidades y sus relaciones, la información es cargada en Power BI para construir un modelo de datos, desarrollar indicadores y crear el dashboard solicitado.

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

# 5. Construcción del Modelo en Power BI

Una vez identificadas las relaciones mediante Python, se inició la construcción del modelo analítico en Power BI.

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

# 6. Decisiones de Modelado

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

Esta decisión mantiene un modelo en estrella sencillo, evita rutas ambiguas de filtrado y conserva el conocimiento obtenido durante el análisis automatizado realizado en Python.

---

# 7. Estado Actual del Proyecto

Actualmente se han completado las siguientes actividades.

## Python

- ✅ Perfilado automático de entidades.
- ✅ Descubrimiento automático de relaciones.
- ✅ Generación de reportes técnicos.

## Power BI

- ✅ Importación de las tres fuentes de datos.
- ✅ Limpieza y validación mediante Power Query.
- ✅ Construcción inicial del modelo.
- ✅ Configuración de relaciones principales.

---

# 8. Próximos Pasos

Las siguientes actividades corresponden a la fase final del proyecto.

- Construcción de medidas DAX.
- Desarrollo de indicadores de negocio.
- Diseño del dashboard.
- Elaboración del informe final.
- Validación funcional de la solución.