# Auto Template Studio

Software para crear y generar plantillas automáticamente.

## Qué incluye
- API REST con FastAPI para listar, crear/actualizar y renderizar plantillas.
- Motor de plantillas con Jinja2 y validación estricta de variables.
- Interfaz web simple para probar la generación en tiempo real.
- Persistencia en JSON (`data/templates.json`) con plantillas por defecto.

## Ejecutar localmente
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
uvicorn app.main:app --reload
```

Abrir: `http://localhost:8000`

## Endpoints principales
- `GET /health`
- `GET /api/templates`
- `POST /api/templates`
- `POST /api/templates/{slug}/render`

## Ejemplo rápido de render
```bash
curl -X POST http://localhost:8000/api/templates/email-bienvenida/render \
  -H 'Content-Type: application/json' \
  -d '{"variables":{"nombre":"Ana","empresa":"NovaTech","fecha_inicio":"2026-03-01"}}'
```
