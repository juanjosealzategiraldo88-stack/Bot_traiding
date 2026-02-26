import json
from pathlib import Path

from app.default_templates import DEFAULT_TEMPLATES
from app.schemas import TemplateDefinition


class TemplateStore:
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._ensure_db()

    def _ensure_db(self) -> None:
        if not self.db_path.exists() or self.db_path.stat().st_size == 0:
            self._write(DEFAULT_TEMPLATES)

    def _read(self) -> list[dict]:
        return json.loads(self.db_path.read_text(encoding="utf-8"))

    def _write(self, templates: list[dict]) -> None:
        self.db_path.write_text(
            json.dumps(templates, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def list_templates(self) -> list[TemplateDefinition]:
        return [TemplateDefinition(**template) for template in self._read()]

    def get_template(self, slug: str) -> TemplateDefinition | None:
        for template in self.list_templates():
            if template.slug == slug:
                return template
        return None

    def upsert_template(self, payload: TemplateDefinition) -> TemplateDefinition:
        templates = self._read()
        found = False
        for idx, current in enumerate(templates):
            if current["slug"] == payload.slug:
                templates[idx] = payload.model_dump()
                found = True
                break

        if not found:
            templates.append(payload.model_dump())

        self._write(templates)
        return payload
