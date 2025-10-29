from fastapi.testclient import TestClient
from src.app.main import app
import uuid

client = TestClient(app)

def test_end_to_end_qr_generation_and_verification():
    # Step 1: Generate a QR code for a test employee
    employee_data = {
        "employee_id": "XY-1001",
        "name": "Ana Pérez",
        "role": "Ingeniera DevOps",
        "photo_url": "https://example.com/ana.jpg",
        "status": "active"
    }
    
    # Create a token for the employee
    response = client.post("/api/v1/tokens", json=employee_data)
    assert response.status_code == 201
    token = response.json().get("token")
    assert token is not None

    # Step 2: Generate QR code with the token
    qr_response = client.get(f"/api/v1/qr/{token}")
    assert qr_response.status_code == 200
    assert "image/png" in qr_response.headers["Content-Type"]

    # Step 3: Verify the token by scanning the QR code
    verify_response = client.get(f"/api/v1/verify/{token}")
    assert verify_response.status_code == 200
    assert employee_data["name"] in verify_response.text
    assert employee_data["role"] in verify_response.text
    assert employee_data["status"] in verify_response.text

def test_revoked_token():
    # Step 1: Generate a QR code for a test employee
    employee_data = {
        "employee_id": "XY-1002",
        "name": "Juan López",
        "role": "Desarrollador Backend",
        "photo_url": "https://example.com/juan.jpg",
        "status": "active"
    }
    
    # Create a token for the employee
    response = client.post("/api/v1/tokens", json=employee_data)
    assert response.status_code == 201
    token = response.json().get("token")
    assert token is not None

    # Step 2: Revoke the token
    revoke_response = client.delete(f"/api/v1/tokens/{token}")
    assert revoke_response.status_code == 204

    # Step 3: Attempt to verify the revoked token
    verify_response = client.get(f"/api/v1/verify/{token}")
    assert verify_response.status_code == 404
    assert "Token not found" in verify_response.text