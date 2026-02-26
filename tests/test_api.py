from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'


def test_templates_and_render_flow():
    templates = client.get('/api/templates')
    assert templates.status_code == 200
    assert len(templates.json()) >= 1

    slug = templates.json()[0]['slug']
    body = {'variables': {'nombre': 'Ana', 'empresa': 'NovaTech', 'fecha_inicio': '2026-03-01'}}
    rendered = client.post(f'/api/templates/{slug}/render', json=body)
    assert rendered.status_code == 200
    assert rendered.json()['template_slug'] == slug
