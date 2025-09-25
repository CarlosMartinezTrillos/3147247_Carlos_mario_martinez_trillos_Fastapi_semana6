import pytest
from photo.sesion import create_sesion, duracion_horas, sesion_resumen, validar_sesion_dict, Sesion
import datetime

def test_create_sesion_ok():
    s = create_sesion(1, 'Ana Perez', '2025-09-01', 90)
    assert isinstance(s, Sesion)
    assert s.cliente == 'Ana Perez'
    assert s.duracion_minutos == 90
    assert s.fecha == datetime.date(2025,9,1)

def test_duracion_horas():
    s = create_sesion(2, 'Cliente', '2025-09-02', 30)
    assert duracion_horas(s) == 0.5

def test_sesion_resumen_contains_fields():
    s = create_sesion(3, 'A', '2025-09-03', 120)
    resumen = sesion_resumen(s)
    assert 'Sesion 3' in resumen
    assert 'duracion: 120 min' in resumen

def test_invalid_fecha_raises():
    with pytest.raises(ValueError):
        create_sesion(4, 'B', '2025/09/04', 45)

def test_negative_duration_raises():
    with pytest.raises(ValueError):
        create_sesion(5, 'C', '2025-09-05', -10)

def test_validar_sesion_dict_ok():
    data = {'id':6,'cliente':'D','fecha':'2025-09-06','duracion_minutos':60}
    s = validar_sesion_dict(data)
    assert s.id == 6
    assert s.duracion_minutos == 60

def test_validar_sesion_dict_missing_key():
    with pytest.raises(ValueError):
        validar_sesion_dict({'id':7,'cliente':'E','duracion_minutos':30})
