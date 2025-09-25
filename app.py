from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from photo.sesion import create_sesion, sesion_resumen


app = FastAPI(title="Sesiones Fotografía")

# Modelo de entrada para la API
class SesionIn(BaseModel):
    id: int
    cliente: str
    fecha: str
    duracion_minutos: int

@app.get("/")
def root():
    return {"mensaje": "API de Sesiones Fotografía en marcha. Usa POST /sesiones para crear sesiones."}

@app.post("/sesiones/")
def crear_sesion(data: SesionIn):
    """Crea una sesión y devuelve su resumen."""
    try:
        sesion = create_sesion(
            id=data.id,
            cliente=data.cliente,
            fecha=data.fecha,
            duracion_minutos=data.duracion_minutos
        )
        return {
            "ok": True,
            "resumen": sesion_resumen(sesion)
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
