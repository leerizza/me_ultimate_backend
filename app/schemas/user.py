"""
User schemas - Fixed to match actual User model
"""
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from uuid import UUID


class UserBase(BaseModel):
    username: str
    name: str  # Changed from full_name to match model
    role: str  # Changed from role_id to match model
    email: Optional[EmailStr] = None


class UserCreate(BaseModel):
    username: str
    password: str
    name: str  # Changed from full_name
    role: str  # Changed from role_id, using string like "ADMIN", "MANAGER", "STAFF"
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    is_active: Optional[bool] = True


class UserUpdate(BaseModel):
    name: Optional[str] = None  # Changed from full_name
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None  # Changed from role_id
    is_active: Optional[bool] = None


class UserResponse(UserBase):
    id: UUID
    organization_id: UUID
    outlet_id: Optional[UUID] = None
    is_active: bool
    last_login: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True
