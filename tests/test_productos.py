from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_productos():
    response = client.get("/productos")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_producto():
    payload = {
        "name": "Teclado Mecánico",
        "precio": 75.00,
        "descripcion": "Teclado RGB switch blue"
    }
    response = client.post("/productos", json=payload)
    assert response.status_code == 200
    assert response.json()["message"] == "Producto creado con éxito"