from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from uuid import uuid4
from datetime import datetime, timedelta
from ..services.token_service import TokenService
from ..services.qr_generator import QRGenerator
from ..services.storage import Storage

router = APIRouter()

class Employee(BaseModel):
    employee_id: str
    name: str
    role: str
    photo_url: str
    status: str

@router.post("/generate_qr")
async def generate_qr(employee: Employee):
    token = TokenService.create_token(employee.employee_id)
    qr_image = QRGenerator.generate_qr_with_logo(token, employee.photo_url)
    return {"token": token, "qr_image": qr_image}

@router.get("/verify/{token}")
async def verify_token(token: str):
    employee_data = TokenService.verify_token(token)
    if not employee_data:
        raise HTTPException(status_code=404, detail="Token not found or expired")
    
    return employee_data

@router.get("/employee/{employee_id}")
async def get_employee(employee_id: str):
    employee_data = Storage.get_employee(employee_id)
    if not employee_data:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    return employee_data