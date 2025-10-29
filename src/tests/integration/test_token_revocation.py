import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.token_service import TokenService

client = TestClient(app)

@pytest.fixture
def valid_token():
    # Create a valid token for testing
    token_service = TokenService()
    token = token_service.create_token(employee_id="XY-1001")
    return token

@pytest.fixture
def revoked_token(valid_token):
    # Simulate revoking the token
    token_service = TokenService()
    token_service.revoke_token(valid_token)
    return valid_token

def test_revoked_token_cannot_resolve(revoked_token):
    response = client.get(f"/api/v1/verify/{revoked_token}")
    assert response.status_code == 404
    assert response.json() == {"detail": "Token is invalid or has been revoked."}

def test_active_token_resolves_correctly(valid_token):
    response = client.get(f"/api/v1/verify/{valid_token}")
    assert response.status_code == 200
    assert "name" in response.json()
    assert response.json()["employee_id"] == "XY-1001"