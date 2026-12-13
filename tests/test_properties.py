import pytest

from app import create_app
from app.routes import properties as properties_route
from app.services import PropertyService
from app.store import PropertyStore


@pytest.fixture(autouse=True)
def reset_property_store():
    """Reinicia el almacén en memoria antes de cada prueba para evitar estado compartido."""
    fresh_store = PropertyStore()
    properties_route._store = fresh_store
    properties_route._service = PropertyService(fresh_store)
    yield


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_create_and_list_property_success(client):
    payload = {
        "code": "torre-a-101",
        "name": "Apartamento 101 Torre A",
        "property_type": "apartamento",
        "address": "Av. Principal, Edif. Torre A, Piso 1",
        "monthly_rent_ref": "450.00",
    }

    create_resp = client.post("/properties", json=payload)
    assert create_resp.status_code == 201
    created = create_resp.get_json()["data"]
    assert created["id"] == 1
    assert created["code"] == "TORRE-A-101"
    assert created["status"] == "disponible"
    assert created["monthly_rent_ref"] == "450.00"

    list_resp = client.get("/properties")
    assert list_resp.status_code == 200
    body = list_resp.get_json()
    assert body["count"] == 1
    assert body["data"][0]["code"] == "TORRE-A-101"


@pytest.mark.parametrize(
    "invalid_payload",
    [
        # Campo obligatorio faltante (address)
        {
            "code": "LOC-01",
            "name": "Local Planta Baja",
            "property_type": "local",
            "monthly_rent_ref": 800,
        },
        # Tipo de propiedad inválido
        {
            "code": "LOC-02",
            "name": "Galpón Industrial",
            "property_type": "galpon",
            "address": "Zona Industrial",
            "monthly_rent_ref": 1200,
        },
        # Canon mensual menor o igual a 0
        {
            "code": "OFI-01",
            "name": "Oficina 3B",
            "property_type": "oficina",
            "address": "Centro Empresarial",
            "monthly_rent_ref": 0,
        },
        # Canon mensual negativo
        {
            "code": "OFI-02",
            "name": "Oficina 4B",
            "property_type": "oficina",
            "address": "Centro Empresarial",
            "monthly_rent_ref": -150,
        },
        # Canon mensual no numérico
        {
            "code": "OFI-03",
            "name": "Oficina 5B",
            "property_type": "oficina",
            "address": "Centro Empresarial",
            "monthly_rent_ref": "abc",
        },
    ],
)
def test_create_property_validation_errors(client, invalid_payload):
    resp = client.post("/properties", json=invalid_payload)
    assert resp.status_code == 400
    assert "error" in resp.get_json()

    list_resp = client.get("/properties")
    assert list_resp.get_json()["count"] == 0


def test_create_property_duplicate_code_returns_409(client):
    payload = {
        "code": "TORRE-A-101",
        "name": "Apartamento 101",
        "property_type": "apartamento",
        "address": "Av. Principal",
        "monthly_rent_ref": "500.00",
    }

    first = client.post("/properties", json=payload)
    assert first.status_code == 201

    duplicate = client.post(
        "/properties",
        json={**payload, "code": "  torre-a-101  ", "name": "Otro nombre"},
    )
    assert duplicate.status_code == 409
    assert "error" in duplicate.get_json()