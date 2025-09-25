# MARTINEZ TRILLOS - Fotografía (sesion)

**Asignación:** MARTINEZ TRILLOS  | Fotografía | sesion  | `photo_` | `test_photo`

Este repositorio contiene una implementación pequeña y auto-contenida para la entidad **sesion** (fotografía),
junto con tests automáticos usando `pytest`. Está pensada para cumplir las prácticas de la ficha 3147247
(prácticas de testing, endpoints simulados y cobertura).

## Estructura de carpetas creada
```
/martinez_trillos_fotografia
├─ src/
│  └─ photo/
│     ├─ __init__.py
│     └─ sesion.py        # implementación principal (entity: Sesion)
├─ tests/
│  └─ test_photo.py       # pruebas unitarias (module: test_photo)
├─ requirements.txt
└─ README.md
```

## Cómo ejecutar (instrucciones específicas)
1. Abrir una terminal en la carpeta del proyecto (por ejemplo `cd martinez_trillos_fotografia`).
2. Crear y activar un entorno virtual (recomendado):
   - Linux / macOS:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   - Windows (PowerShell):
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Ejecutar tests con pytest:
   ```bash
   pytest -q
   ```
5. Ejemplos de uso manual (Python REPL):
   ```python
   from photo.sesion import create_sesion, sesion_resumen
   s = create_sesion(1,'Cliente','2025-09-10',90)
   print(sesion_resumen(s))
   ```

## Notas importantes sobre la entrega y correspondencia con las prácticas
- Prefijo de archivos / módulo de pruebas solicitado: `photo_` / `test_photo`.
- Módulo principal: `photo.sesion` (entidad `sesion`).
- Los tests usan `pytest` y cubren validaciones de fecha, duración y resumen legible.
- Si necesitas endpoints HTTP (flask/fastapi) para la parte de "endpoint-testing", puedo agregar una pequeña app y tests contra ella — dime si la quieres incluida y la creo aquí mismo.
