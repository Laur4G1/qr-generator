import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.token_service import TokenService
from app.models.employee import Employee

client = TestClient(app)

@pytest.fixture
def create_employee():
    employee = Employee(
        employee_id="XY-1001",
        name="Ana Pérez",
        role="Ingeniera DevOps",
        photo_url="https://example.com/ana.jpg",
        status="active"
    )
    return employee

@pytest.fixture
def valid_token(create_employee):
    token_service = TokenService()
    token = token_service.create_token(create_employee.employee_id)
    return token

def test_token_resolution(valid_token, create_employee):
    response = client.get(f"/api/v1/verify/{valid_token}")
    assert response.status_code == 200
    assert response.json()["employee_id"] == create_employee.employee_id
    assert response.json()["name"] == create_employee.name
    assert response.json()["role"] == create_employee.role
    assert response.json()["status"] == create_employee.status

def test_token_resolution_invalid_token():
    response = client.get("/api/v1/verify/invalid-token")
    assert response.status_code == 404
    assert response.json()["detail"] == "Token not found or expired."