from datetime import datetime, timedelta
import os
import hmac
import hashlib
import base64
import uuid

SECRET_KEY = os.getenv("SECRET_KEY", "your_secret_key")

def generate_token(employee_id: str, expiration_minutes: int = 60) -> str:
    token_data = {
        "employee_id": employee_id,
        "exp": (datetime.utcnow() + timedelta(minutes=expiration_minutes)).timestamp()
    }
    token = base64.urlsafe_b64encode(uuid.uuid4().bytes).decode('utf-8')
    signature = hmac.new(SECRET_KEY.encode(), token.encode(), hashlib.sha256).hexdigest()
    return f"{token}.{signature}"

def validate_token(token: str) -> dict:
    try:
        token_parts = token.split('.')
        if len(token_parts) != 2:
            return None
        
        token_value, signature = token_parts
        expected_signature = hmac.new(SECRET_KEY.encode(), token_value.encode(), hashlib.sha256).hexdigest()
        
        if not hmac.compare_digest(expected_signature, signature):
            return None
        
        employee_data = base64.urlsafe_b64decode(token_value).decode('utf-8')
        employee_info = eval(employee_data)  # Replace with a proper deserialization method
        if employee_info['exp'] < datetime.utcnow().timestamp():
            return None
        
        return employee_info
    except Exception as e:
        return None

def revoke_token(token: str) -> None:
    # Implement token revocation logic, e.g., store revoked tokens in a database
    pass