"""
Stock Transfer schemas
"""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID
from decimal import Decimal


class StockTransferItemBase(BaseModel):
    ingredient_id: UUID
    qty_shipped: Decimal  # Renamed from qty
    qty_received: Decimal = 0
    unit_id: UUID


class StockTransferItemCreate(BaseModel):
    ingredient_id: UUID
    qty_shipped: Decimal
    unit_id: UUID


class StockTransferItemResponse(StockTransferItemBase):
    id: UUID
    stock_transfer_id: UUID
    ingredient_name: Optional[str] = None
    unit_symbol: Optional[str] = None
    
    class Config:
        from_attributes = True


class StockTransferBase(BaseModel):
    from_outlet_id: UUID
    to_outlet_id: UUID
    stock_request_id: Optional[UUID] = None
    notes: Optional[str] = None


class StockTransferCreate(StockTransferBase):
    items: List[StockTransferItemCreate]


class StockTransferResponse(StockTransferBase):
    id: UUID
    transfer_number: str  # Auto-generated
    status: str  # DRAFT/SHIPPED/RECEIVED
    shipped_at: Optional[datetime] = None
    received_at: Optional[datetime] = None
    created_at: datetime
    
    # Sync fields
    last_sync_at: Optional[datetime] = None
    sync_status: str = "SYNCED"
    
    # Joined fields
    from_outlet_name: Optional[str] = None
    to_outlet_name: Optional[str] = None
    items: List[StockTransferItemResponse] = []
    
    class Config:
        from_attributes = True
