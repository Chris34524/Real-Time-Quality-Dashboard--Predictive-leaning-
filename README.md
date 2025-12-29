# Real-Time Quality Dashboard (Predictive-leaning)

## Descripción

Servicio backend para exponer KPIs de calidad en tiempo (casi) real y servir
como fuente de datos para dashboards (Grafana, front-end propio, etc.).
La idea es unificar información de PDI, Andon, baterías, visión de defectos,
incidentes, etc., en una vista de calidad central.

## Estado actual (MVP técnico end-to-end)

Backend FastAPI (`backend/main.py`) con:

- `GET /health`
  - Verifica que el servicio está vivo.

- `GET /quality/summary`
  - Devuelve un resumen **dummy** de calidad para un periodo ficticio.
  - Incluye:
    - Rango de fechas.
    - Unidades inspeccionadas.
    - Defectos totales.
    - PPM.
    - FPY (First Pass Yield).
    - Pareto por modelo.
    - Pareto por área.
    - Top tipos de defecto.

Ejemplo simplificado de respuesta:

```json
{
  "date_from": "2025-12-10",
  "date_to": "2025-12-17",
  "total_units": 120,
  "total_defects": 18,
  "ppm": 150000.0,
  "fpy": 0.85,
  "pareto_by_model": [
    { "label": "S3", "count": 7, "percentage": 38.9 }
  ],
  "pareto_by_area": [
    { "label": "PDI Exterior", "count": 6, "percentage": 33.3 }
  ],
  "top_defect_types": {
    "Pintura / Estética": 6,
    "Ajuste / Ensamble": 5
  }
}
