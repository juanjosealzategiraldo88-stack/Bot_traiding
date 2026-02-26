from pydantic import BaseModel, Field


class TemplateDefinition(BaseModel):
    slug: str = Field(..., description="Identificador único de la plantilla")
    name: str = Field(..., description="Nombre visible de la plantilla")
    description: str = Field(default="", description="Descripción corta")
    body: str = Field(..., description="Contenido usando variables Jinja2")


class TemplateRenderRequest(BaseModel):
    variables: dict[str, str | int | float | bool] = Field(default_factory=dict)


class GeneratedTemplate(BaseModel):
    template_slug: str
    rendered: str
