"""
Authentication schemas
"""
from pydantic import BaseModel, EmailStr
from typing import Optional, Dict
from uuid import UUID


class UserLogin(BaseModel):
    """Login request schema"""
    username: str
    password: str


class UserRegister(BaseModel):
    """Register request schema"""
    username: str
    email: EmailStr
    name: str
    password: str
    role: Optional[str] = "CASHIER"
    organization_id: UUID
    outlet_id: Optional[UUID] = None


class UserResponse(BaseModel):
    """User response schema"""
    id: UUID
    email: str
    username: str
    name: str
    role: str
    organization_id: UUID
    outlet_id: Optional[UUID] = None
    is_active: bool
    
    class Config:
        from_attributes = True


class Token(BaseModel):
    """Token response schema"""
    access_token: str
    token_type: str = "bearer"
    user: Optional[Dict] = None


class TokenData(BaseModel):
    """Token data for JWT payload"""
    user_id: str
    email: str
    username: str
    role: str
    organization_id: str
    outlet_id: Optional[str] = None


class ChangePasswordRequest(BaseModel):
    """Change password request"""
    current_password: str
    new_password: str


# Aliases for backward compatibility
LoginRequest = UserLogin
RegisterRequest = UserRegister
LoginResponse = Token
