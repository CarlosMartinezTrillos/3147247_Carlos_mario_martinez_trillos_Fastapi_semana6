from dataclasses import dataclass, field
from typing import Optional, Dict
import datetime

@dataclass
class Sesion:
    id: int
    cliente: str
    fecha: datetime.date
    duracion_minutos: int
    tipo: str = 'sesion'
    metadata: Dict[str, str] = field(default_factory=dict)

def create_sesion(id: int, cliente: str, fecha: str, duracion_minutos: int, metadata: Optional[dict]=None) -> Sesion:
    """Crea y devuelve un objeto Sesion.

    Args:
        id: identificador único (int)
        cliente: nombre del cliente (str)
        fecha: fecha en formato 'YYYY-MM-DD' (str)
        duracion_minutos: duración estimada en minutos (int)
        metadata: diccionario opcional con datos adicionales

    Returns:
        Sesion
    Raises:
        ValueError: si la fecha no está en formato correcto o duración negativa.
    """
    try:
        fecha_obj = datetime.date.fromisoformat(fecha)
    except Exception as e:
        raise ValueError('fecha debe estar en formato YYYY-MM-DD') from e
    if duracion_minutos < 0:
        raise ValueError('duracion_minutos no puede ser negativa')
    return Sesion(id=id, cliente=cliente, fecha=fecha_obj, duracion_minutos=duracion_minutos, metadata=metadata or {})

def duracion_horas(s: Sesion) -> float:
    """Devuelve la duración en horas con 2 decimales."""
    return round(s.duracion_minutos / 60.0, 2)

def sesion_resumen(s: Sesion) -> str:
    """Genera un resumen legible de la sesión."""
    return f"Sesion {s.id} | cliente: {s.cliente} | fecha: {s.fecha.isoformat()} | duracion: {s.duracion_minutos} min ({duracion_horas(s)} h)"

def validar_sesion_dict(data: dict) -> Sesion:
    """Valida un dict y construye una Sesion usando create_sesion."""
    required = ['id','cliente','fecha','duracion_minutos']
    for k in required:
        if k not in data:
            raise ValueError(f'Missing required key: {k}')
    return create_sesion(int(data['id']), str(data['cliente']), str(data['fecha']), int(data['duracion_minutos']), metadata=data.get('metadata'))
