# Análisis de Operaciones — Prueba Técnica

Análisis del proceso transaccional de una entidad financiera: perfilado automático de fuentes de datos, descubrimiento de relaciones entre tablas, y tablero de indicadores en Power BI.

## Dashboard

![Dashboard Power BI](tablero/imagenes/dashboard.png)

## 📄 Dónde está cada entregable

- **Documento de conclusiones**: [`documentos/informe-final.docx`](documentos/informe-final.docx)
- **Documento técnico** (metodología ETL, modelo de datos, decisiones): [`documentos/documento-tecnico.md`](documentos/documento-tecnico.md)
- **Tablero**: [`tablero/analisis_operaciones.pbix`](tablero/analisis_operaciones.pbix) 

## 🗂️ Estructura del proyecto

```
codigo/         Scripts de Python (perfilado y descubrimiento de relaciones)
datos/entrada/  Archivos de origen (CSV, JSON, TXT)
reportes/       Salidas generadas por los scripts (perfil, relaciones, diccionario analítico)
documentos/     Documento técnico y documento de conclusiones
tablero/        Archivo .pbix de Power BI
```

## ⚙️ Cómo correr el análisis de Python

```bash
python codigo/perfilador_entidades.py
python codigo/descubridor_relaciones.py
python codigo/perfil_analitico.py
```

Genera `reportes/01_perfil_entidades.json`, `02_relaciones.json`, `03_perfil_analitico.md` y `.xlsx`.

## 🧠 En breve, qué hace el proyecto

1. **Perfila** cada archivo de origen sin importar su formato, e identifica columnas candidatas a llave (únicas y sin nulos).
2. **Descubre relaciones entre tablas comparando valores reales**, no nombres de columna — así encuentra conexiones aunque las columnas se llamen distinto en cada tabla.
3. Ese modelo, validado con evidencia, se usa como base para configurar las relaciones en Power BI y construir los indicadores del tablero.
