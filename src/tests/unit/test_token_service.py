import pytest
from uuid import uuid4
from app.services.token_service import TokenService

@pytest.fixture
def token_service():
    return TokenService()

def test_create_token(token_service):
    token = token_service.create_token()
    assert token is not None
    assert len(token) == 36  # UUID length

def test_token_expiration(token_service):
    token = token_service.create_token(expiration_minutes=1)
    assert token_service.is_token_valid(token) is True
    # Simulate waiting for expiration
    token_service.expire_token(token)
    assert token_service.is_token_valid(token) is False

def test_revoke_token(token_service):
    token = token_service.create_token()
    assert token_service.is_token_valid(token) is True
    token_service.revoke_token(token)
    assert token_service.is_token_valid(token) is False

def test_unguessable_token(token_service):
    tokens = {token_service.create_token() for _ in range(100)}
    assert len(tokens) == 100  # Ensure all tokens are unique

def test_token_resolution(token_service):
    token = token_service.create_token()
    employee_data = {"employee_id": "XY-1001", "name": "Ana Pérez", "role": "Ingeniera DevOps", "photo_url": "https://example.com/ana.jpg", "status": "active"}
    token_service.store_employee_data(token, employee_data)
    resolved_data = token_service.resolve_token(token)
    assert resolved_data == employee_data

def test_token_revocation_removes_data(token_service):
    token = token_service.create_token()
    employee_data = {"employee_id": "XY-1001", "name": "Ana Pérez", "role": "Ingeniera DevOps", "photo_url": "https://example.com/ana.jpg", "status": "active"}
    token_service.store_employee_data(token, employee_data)
    token_service.revoke_token(token)
    resolved_data = token_service.resolve_token(token)
    assert resolved_data is None  # Data should be removed after revocation