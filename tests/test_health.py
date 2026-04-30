from fastapi.testclient import TestClient

from src.app.main import app


def test_health_returns_ok() -> None:
    client = TestClient(app)
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_extract_returns_501_until_mvp() -> None:
    """Garante que o endpoint /extract está declarado mas não implementado.

    Quando o passo MVP completar, este teste será substituído por um teste
    real de caminho feliz contra o endpoint /extract funcional.
    """
    client = TestClient(app)
    response = client.post("/extract", json={"text": "qualquer coisa"})

    assert response.status_code == 501
