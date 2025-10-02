from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_full_flow():
    # Resetar o estado
    r = client.post("/reset")
    assert r.status_code == 200
    assert r.json() == {}

    # Consultar saldo de conta inexistente
    r = client.get("/balance", params={"account_id": "100"})
    assert r.status_code == 404
    assert r.text == "0"

    # Fazer depósito
    r = client.post("/event", json={"type": "deposit", "destination": "100", "amount": 10})
    assert r.status_code == 201
    assert r.json() == {"destination": {"id": "100", "balance": 10}}

    # Consultar saldo da conta
    r = client.get("/balance", params={"account_id": "100"})
    assert r.status_code == 200
    assert r.text == "10"

    # Fazer saque
    r = client.post("/event", json={"type": "withdraw", "origin": "100", "amount": 5})
    assert r.status_code == 201
    assert r.json() == {"origin": {"id": "100", "balance": 5}}

    # Fazer transferência
    r = client.post("/event", json={"type": "transfer", "origin": "100", "destination": "200", "amount": 5})
    assert r.status_code == 201
    assert r.json() == {
        "origin": {"id": "100", "balance": 0},
        "destination": {"id": "200", "balance": 5},
    }

    # Transferência inválida (saldo insuficiente)
    r = client.post("/event", json={"type": "transfer", "origin": "100", "destination": "200", "amount": 1})
    assert r.status_code == 404
    assert r.text == "0"
