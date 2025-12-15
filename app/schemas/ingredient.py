"""
Ingredient schemas - Adapted for offline-first backend
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class IngredientBase(BaseModel):
    name: str
    category: Optional[str] = None


class IngredientCreate(IngredientBase):
    default_unit_id: UUID  # Matches our model


class IngredientUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    default_unit_id: Optional[UUID] = None


class IngredientResponse(IngredientBase):
    id: UUID
    default_unit_id: UUID
    origin_source: str = "LOCAL"  # LOCAL/CENTRAL/CLOUD
    created_at: datetime
    updated_at: datetime
    
    # Sync fields (for offline-first)
    last_sync_at: Optional[datetime] = None
    sync_status: str = "SYNCED"
    is_deleted: bool = False
    version: int = 1
    
    # Joined fields
    default_unit_name: Optional[str] = None
    default_unit_symbol: Optional[str] = None
    
    class Config:
        from_attributes = True
