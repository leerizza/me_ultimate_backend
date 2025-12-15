"""
Outlet schemas - Adapted for offline-first backend
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class OutletBase(BaseModel):
    name: str
    type: str  # OUTLET or CENTRAL
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class OutletCreate(OutletBase):
    pass


class OutletUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    is_active: Optional[bool] = None


class OutletResponse(OutletBase):
    id: UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    # Sync fields
    last_sync_at: Optional[datetime] = None
    sync_status: str = "SYNCED"
    is_deleted: bool = False
    version: int = 1
    
    class Config:
        from_attributes = True
