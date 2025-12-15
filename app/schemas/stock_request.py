"""
Stock Request schemas
"""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID
from decimal import Decimal


class StockRequestItemBase(BaseModel):
    ingredient_id: UUID
    requested_qty: Decimal
    unit_id: UUID  # Renamed from requested_unit_id
    notes: Optional[str] = None


class StockRequestItemCreate(StockRequestItemBase):
    pass


class StockRequestItemResponse(StockRequestItemBase):
    id: UUID
    stock_request_id: UUID
    approved_qty: Decimal = 0
    ingredient_name: Optional[str] = None
    unit_symbol: Optional[str] = None
    
    class Config:
        from_attributes = True


class StockRequestBase(BaseModel):
    from_outlet_id: UUID
    to_outlet_id: UUID
    notes: Optional[str] = None


class StockRequestCreate(StockRequestBase):
    items: List[StockRequestItemCreate]


class StockRequestResponse(StockRequestBase):
    id: UUID
    request_number: str  # Auto-generated
    status: str  # PENDING/APPROVED/REJECTED
    created_by: UUID
    approved_by: Optional[UUID] = None
    created_at: datetime
    updated_at: datetime
    
    # Sync fields
    last_sync_at: Optional[datetime] = None
    sync_status: str = "SYNCED"
    
    # Joined fields
    from_outlet_name: Optional[str] = None
    to_outlet_name: Optional[str] = None
    items: List[StockRequestItemResponse] = []
    
    class Config:
        from_attributes = True


class ApproveStockRequestItem(BaseModel):
    item_id: UUID
    approved_qty: Decimal


class ApproveStockRequest(BaseModel):
    items: List[ApproveStockRequestItem]
