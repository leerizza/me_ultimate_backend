"""
Unit and Unit Conversion schemas
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class UnitBase(BaseModel):
    name: str
    symbol: str  # Changed from abbreviation
    is_base_unit: bool = False  # Changed from unit_type


class UnitCreate(UnitBase):
    pass


class UnitResponse(UnitBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


class UnitConversionBase(BaseModel):
    ingredient_id: Optional[UUID] = None  # Make optional
    from_unit_id: UUID
    to_unit_id: UUID
    multiplier: float  # Changed back from conversion_factor


class UnitConversionCreate(UnitConversionBase):
    pass


class UnitConversionResponse(UnitConversionBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True
