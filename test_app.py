from app import app


def test_health_ok():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    dados = resp.get_json()
    assert dados["status"] == "ok"
    # Falha proposital para evidenciar a barreira de CI
    assert dados["aluno_id"] == "aluno-9999"


def test_put_invalido_retorna_400():
    client = app.test_client()
    resp = client.put("/itens/1", json={"device_id": "dev-0313"})
    assert resp.status_code == 400
