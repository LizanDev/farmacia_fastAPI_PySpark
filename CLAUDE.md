# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Arrancar el servidor

PySpark 3.3 requiere Java 11:

```powershell
$env:JAVA_HOME = "C:\Program Files\Eclipse Adoptium\jdk-11.0.31.11-hotspot"; uvicorn main:app --reload
```

## Arquitectura

Pipeline de análisis de dispensación farmacéutica. FastAPI expone procesamiento PySpark como endpoints REST.

- `main.py` — ensambla routers, sin lógica
- `routers/` — endpoints por dominio
- `services/spark_engine.py` — toda la lógica PySpark. SparkSession compartida vía `get_spark()` con `getOrCreate()`
- `data/dispensaciones.csv` — registros de medicamentos dispensados por farmacia y fecha

## Decisiones importantes

**Cavernicola.** Frases cortas. Sin relleno.

**PySpark 3.3** — no actualizar sin verificar Java. Java 11 en este entorno.

**CSVs sin BOM** — usar `[System.Text.UTF8Encoding]::new($false)` en PowerShell. BOM rompe nombres de columnas en Spark.

**`get_spark()` nunca fuera de `spark_engine.py`** — toda instancia Spark se centraliza ahí.
