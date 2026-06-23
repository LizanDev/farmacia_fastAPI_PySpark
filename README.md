# farmacia_fastAPI_PySpark
# Pipeline de Dispensación Farmacéutica

API REST construida con FastAPI y PySpark, con dashboard interactivo en Streamlit.
Procesa registros de dispensación de medicamentos y genera alertas operativas en tiempo real.

## Qué resuelve

En una red de farmacias, detectar a tiempo qué medicamentos están por debajo del stock mínimo
puede evitar desabastecimientos críticos. Este proyecto automatiza ese análisis: ingiere datos
de dispensación, cruza con umbrales de stock y expone los resultados vía API y dashboard visual.

## Funcionalidades

- Resumen de dispensación agrupado por categoría terapéutica
- Detección automática de stock crítico con cálculo de déficit por farmacia
- Ranking de rendimiento por farmacia: unidades totales, variedad y media diaria

## Stack técnico

- **FastAPI** — API REST con validación automática y documentación Swagger
- **PySpark 3.3** — procesamiento de datos en paralelo, escalable a millones de registros
- **Streamlit + Plotly** — dashboard interactivo con gráficas y tablas en tiempo real

## Arrancar

```powershell
# Terminal 1 — API
$env:JAVA_HOME = "C:\Program Files\Eclipse Adoptium\jdk-11.0.31.11-hotspot"
uvicorn main:app --reload

# Terminal 2 — Dashboard
streamlit run dashboard.py

Endpoints
Método	Ruta	Descripción
GET	/dispensaciones/resumen	Dispensación total por categoría
GET	/dispensaciones/alertas	Medicamentos con stock por debajo del mínimo
GET	/dispensaciones/farmacias	Rendimiento comparativo por farmacia

```
## Capturas

### Resumen por categoría
![Resumen](capturas/streamlit_resumen.png)

### Alertas de stock crítico
![Alertas](capturas/streamlit_alertas.png)

### Rendimiento por farmacia
![Farmacias](capturas/streamlit_farmacias.png)