"""
Stock Opname schemas - NEW for offline-first backend
"""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, date
from uuid import UUID
from decimal import Decimal


class StockOpnameItemBase(BaseModel):
    ingredient_id: UUID
    physical_qty: Decimal
    notes: Optional[str] = None


class StockOpnameItemCreate(StockOpnameItemBase):
    pass


class StockOpnameItemResponse(StockOpnameItemBase):
    id: UUID
    opname_id: UUID
    system_qty: Decimal
    variance_qty: Decimal
    variance_percentage: Decimal
    variance_value: Optional[Decimal] = None
    adjustment_reason: Optional[str] = None
    is_approved: bool = False
    counted_at: datetime
    ingredient_name: Optional[str] = None
    
    class Config:
        from_attributes = True


class StockOpnameBase(BaseModel):
    outlet_id: UUID
    opname_date: date
    notes: Optional[str] = None


class StockOpnameCreate(StockOpnameBase):
    pass


class StockOpnameResponse(StockOpnameBase):
    id: UUID
    opname_number: str  # Auto-generated
    status: str  # SCHEDULED/IN_PROGRESS/COMPLETED/SYNCED
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    total_items_counted: int = 0
    total_adjustments: int = 0
    total_variance_value: Optional[Decimal] = None
    performed_by: UUID
    approved_by: Optional[UUID] = None
    sync_triggered_at: Optional[datetime] = None
    sync_completed_at: Optional[datetime] = None
    sync_status: str = "PENDING"
    created_at: datetime
    items: List[StockOpnameItemResponse] = []
    
    # Joined fields
    outlet_name: Optional[str] = None
    performed_by_name: Optional[str] = None
    
    class Config:
        from_attributes = True


class RecordOpnameCount(BaseModel):
    """Record physical count for ingredients"""
    counts: List[StockOpnameItemCreate]


class ApproveOpname(BaseModel):
    """Approve opname and apply adjustments"""
    approved_by: UUID
    apply_adjustments: bool = True
