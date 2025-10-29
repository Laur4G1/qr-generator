import pytest
from unittest.mock import patch, MagicMock
from app.services.storage import StorageService

@pytest.fixture
def storage_service():
    return StorageService()

def test_store_employee(storage_service):
    employee_data = {
        "employee_id": "XY-1001",
        "name": "Ana Pérez",
        "role": "Ingeniera DevOps",
        "photo_url": "https://example.com/ana.jpg",
        "status": "active"
    }
    
    with patch('app.db.dynamo.DynamoDBClient') as mock_dynamo:
        mock_instance = mock_dynamo.return_value
        storage_service.store_employee(employee_data)
        mock_instance.put_item.assert_called_once_with(
            Item=employee_data
        )

def test_get_employee(storage_service):
    employee_id = "XY-1001"
    expected_employee = {
        "employee_id": "XY-1001",
        "name": "Ana Pérez",
        "role": "Ingeniera DevOps",
        "photo_url": "https://example.com/ana.jpg",
        "status": "active"
    }
    
    with patch('app.db.dynamo.DynamoDBClient') as mock_dynamo:
        mock_instance = mock_dynamo.return_value
        mock_instance.get_item.return_value = {'Item': expected_employee}
        
        employee = storage_service.get_employee(employee_id)
        assert employee == expected_employee
        mock_instance.get_item.assert_called_once_with(
            Key={'employee_id': employee_id}
        )

def test_revoke_token(storage_service):
    token = "some-unguessable-token"
    
    with patch('app.db.dynamo.DynamoDBClient') as mock_dynamo:
        mock_instance = mock_dynamo.return_value
        storage_service.revoke_token(token)
        mock_instance.delete_item.assert_called_once_with(
            Key={'token': token}
        )