
from src.app import app


def test_home():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"Inventario Express" in response.data
    assert b"/health" in response.data
    assert b"/products" in response.data


def test_health():
    response = app.test_client().get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "ok"
    assert response.json["message"] == "Sistema de inventario activo"


def test_products():
    response = app.test_client().get("/products")

    assert response.status_code == 200
    assert len(response.json) == 4


def test_product_names():
    response = app.test_client().get("/products")
    names = [product["name"] for product in response.json]

    assert "Arroz" in names
    assert "Aceite" in names


def test_product_stock():
    response = app.test_client().get("/products")

    for product in response.json:
        assert product["stock"] >= 0
