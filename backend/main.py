from datetime import date
from typing import List, Dict

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Real-Time Quality Dashboard API",
    version="0.1.0",
)


class ParetoItem(BaseModel):
    label: str = Field(..., description="Categoría (modelo, área, tipo de defecto, etc.)")
    count: int = Field(..., ge=0, description="Número de defectos")
    percentage: float = Field(..., ge=0, le=100, description="Porcentaje sobre el total [%]")


class QualitySummary(BaseModel):
    date_from: date = Field(..., description="Fecha inicio del periodo")
    date_to: date = Field(..., description="Fecha fin del periodo")
    total_units: int = Field(..., ge=0, description="Unidades inspeccionadas en el periodo")
    total_defects: int = Field(..., ge=0, description="Defectos registrados en el periodo")

    ppm: float = Field(..., ge=0, description="Partes por millón (PPM) de defectos")
    fpy: float = Field(..., ge=0, le=1, description="First Pass Yield (0–1)")

    pareto_by_model: List[ParetoItem] = Field(
        default_factory=list, description="Top modelos por cantidad de defectos"
    )
    pareto_by_area: List[ParetoItem] = Field(
        default_factory=list, description="Top áreas / zonas por defectos"
    )

    top_defect_types: Dict[str, int] = Field(
        default_factory=dict, description="Mapa tipo_defecto → cantidad"
    )


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "quality-dashboard-api",
        "version": "0.1.0",
    }


@app.get("/quality/summary", response_model=QualitySummary)
def get_quality_summary():
    """
    Devuelve un resumen de calidad dummy (datos simulados) para un periodo fijo.
    MVP técnico para probar el dashboard y la API.
    """

    # Periodo ficticio (ej. última semana)
    date_from = date(2025, 12, 10)
    date_to = date(2025, 12, 17)

    total_units = 120
    total_defects = 18

    # Cálculos simples de ejemplo
    ppm = (total_defects / total_units) * 1_000_000  # PPM
    fpy = (total_units - total_defects) / total_units  # First Pass Yield

    pareto_by_model = [
        ParetoItem(label="S3", count=7, percentage=38.9),
        ParetoItem(label="S6", count=5, percentage=27.8),
        ParetoItem(label="S8", count=4, percentage=22.2),
        ParetoItem(label="C9", count=2, percentage=11.1),
    ]

    pareto_by_area = [
        ParetoItem(label="PDI Exterior", count=6, percentage=33.3),
        ParetoItem(label="Interior Cabina", count=5, percentage=27.8),
        ParetoItem(label="Chasis / Tren Motriz", count=4, percentage=22.2),
        ParetoItem(label="Documentación / Etiquetado", count=3, percentage=16.7),
    ]

    top_defect_types = {
        "Pintura / Estética": 6,
        "Ajuste / Ensamble": 5,
        "Eléctrico / Iluminación": 4,
        "Documentación / Etq": 3,
    }

    return QualitySummary(
        date_from=date_from,
        date_to=date_to,
        total_units=total_units,
        total_defects=total_defects,
        ppm=ppm,
        fpy=fpy,
        pareto_by_model=pareto_by_model,
        pareto_by_area=pareto_by_area,
        top_defect_types=top_defect_types,
    )
