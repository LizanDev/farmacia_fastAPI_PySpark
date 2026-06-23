from fastapi import APIRouter, HTTPException
from services.spark_engine import resumen_por_categoria, alertas_stock_critico, rendimiento_por_farmacia

router = APIRouter(prefix="/dispensaciones", tags=["dispensaciones"])

@router.get("/resumen")
def obtener_resumen():
    try:
        return {"resultado": resumen_por_categoria()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/alertas")
def obtener_alertas():
    try:
        alertas = alertas_stock_critico()
        return {"total_alertas": len(alertas), "alertas": alertas}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/farmacias")
def obtener_rendimiento():
    try:
        return {"resultado": rendimiento_por_farmacia()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))