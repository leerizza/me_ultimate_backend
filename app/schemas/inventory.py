"""
Inventory schemas - Adapted for offline-first backend
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID
from decimal import Decimal


class InventoryStockResponse(BaseModel):
    id: UUID
    outlet_id: UUID
    ingredient_id: UUID
    current_qty: Decimal  # Renamed from qty_on_hand
    min_qty: Decimal
    unit_id: UUID
    last_updated_at: Optional[datetime]
    
    # Sync fields
    last_sync_at: Optional[datetime] = None
    sync_status: str = "SYNCED"
    version: int = 1
    
    # Joined fields
    outlet_name: Optional[str] = None
    ingredient_name: Optional[str] = None
    unit_symbol: Optional[str] = None
    is_low_stock: Optional[bool] = False
    
    class Config:
        from_attributes = True


class InventoryLedgerResponse(BaseModel):
    id: UUID
    outlet_id: UUID
    ingredient_id: UUID
    change_qty: Decimal
    balance_after: Decimal
    source_type: str  # PURCHASE/TRANSFER_IN/TRANSFER_OUT/SALE/OPNAME
    source_id: Optional[UUID] = None
    transaction_date: datetime
    created_at: datetime
    
    # Transactional sync fields
    is_synced: bool = False
    synced_at: Optional[datetime] = None
    local_id: Optional[str] = None
    
    # Joined fields
    outlet_name: Optional[str] = None
    ingredient_name: Optional[str] = None
    
    class Config:
        from_attributes = True


class InventoryAdjustmentCreate(BaseModel):
    ingredient_id: UUID
    outlet_id: UUID
    adjustment_qty: Decimal
    unit_id: UUID
    notes: str


# Alias for compatibility
class StockAdjustmentCreate(BaseModel):
    """Stock adjustment schema"""
    outlet_id: UUID
    ingredient_id: UUID
    unit_id: UUID
    change_qty: Decimal
    remarks: Optional[str] = None
