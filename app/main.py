from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from jinja2 import UndefinedError

from app.generator import render_template
from app.schemas import GeneratedTemplate, TemplateDefinition, TemplateRenderRequest
from app.storage import TemplateStore

app = FastAPI(title="Auto Template Studio", version="0.1.0")
store = TemplateStore(Path("data/templates.json"))

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", include_in_schema=False)
def home() -> FileResponse:
    return FileResponse("static/index.html")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/templates", response_model=list[TemplateDefinition])
def list_templates() -> list[TemplateDefinition]:
    return store.list_templates()


@app.post("/api/templates", response_model=TemplateDefinition)
def upsert_template(payload: TemplateDefinition) -> TemplateDefinition:
    return store.upsert_template(payload)


@app.post("/api/templates/{slug}/render", response_model=GeneratedTemplate)
def render(slug: str, payload: TemplateRenderRequest) -> GeneratedTemplate:
    template = store.get_template(slug)
    if not template:
        raise HTTPException(status_code=404, detail="Plantilla no encontrada")

    try:
        rendered = render_template(template.body, payload.variables)
    except UndefinedError as exc:
        raise HTTPException(status_code=400, detail=f"Variable faltante: {exc}") from exc

    return GeneratedTemplate(template_slug=slug, rendered=rendered)
