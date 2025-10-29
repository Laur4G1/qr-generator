from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List
from uuid import uuid4
from datetime import datetime, timedelta
from app.services.token_service import TokenService
from app.services.storage import StorageService

router = APIRouter()
token_service = TokenService()
storage_service = StorageService()

class TokenCreateRequest(BaseModel):
    employee_id: str

class TokenResponse(BaseModel):
    token: str
    expiration: datetime

@router.post("/tokens", response_model=TokenResponse)
async def create_token(request: TokenCreateRequest):
    token = token_service.create_token(request.employee_id)
    expiration = token_service.get_token_expiration(token)
    return TokenResponse(token=token, expiration=expiration)

@router.delete("/tokens/{token_id}")
async def revoke_token(token_id: str):
    success = token_service.revoke_token(token_id)
    if not success:
        raise HTTPException(status_code=404, detail="Token not found or already revoked")
    return {"detail": "Token revoked successfully"}

@router.post("/tokens/regenerate/{token_id}", response_model=TokenResponse)
async def regenerate_token(token_id: str):
    if not token_service.is_token_valid(token_id):
        raise HTTPException(status_code=404, detail="Token not found or expired")
    new_token = token_service.regenerate_token(token_id)
    expiration = token_service.get_token_expiration(new_token)
    return TokenResponse(token=new_token, expiration=expiration)