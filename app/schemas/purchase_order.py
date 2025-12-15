"""
Purchase Order schemas
"""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, date
from uuid import UUID
from decimal import Decimal


class PurchaseOrderItemBase(BaseModel):
    ingredient_id: UUID
    qty_ordered: Decimal
    unit_id: UUID
    unit_cost: Decimal
    notes: Optional[str] = None


class PurchaseOrderItemCreate(PurchaseOrderItemBase):
    pass


class PurchaseOrderItemResponse(PurchaseOrderItemBase):
    id: UUID
    purchase_order_id: UUID
    qty_received: Decimal = 0
    total_cost: Decimal
    ingredient_name: Optional[str] = None
    unit_symbol: Optional[str] = None
    
    class Config:
        from_attributes = True


class PurchaseOrderBase(BaseModel):
    supplier_id: UUID
    outlet_id: UUID
    notes: Optional[str] = None


class PurchaseOrderCreate(PurchaseOrderBase):
    items: List[PurchaseOrderItemCreate]


class PurchaseOrderResponse(PurchaseOrderBase):
    id: UUID
    po_number: str  # Auto-generated
    status: str  # DRAFT/ORDERED/RECEIVED
    total_amount: Optional[Decimal] = None
    ordered_at: Optional[datetime] = None
    received_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    # Sync fields
    last_sync_at: Optional[datetime] = None
    sync_status: str = "SYNCED"
    
    # Joined fields
    supplier_name: Optional[str] = None
    outlet_name: Optional[str] = None
    items: List[PurchaseOrderItemResponse] = []
    
    class Config:
        from_attributes = True


class ReceivePurchaseOrderItem(BaseModel):
    item_id: UUID
    qty_received: Decimal


class ReceivePurchaseOrder(BaseModel):
    items: List[ReceivePurchaseOrderItem]
    received_date: Optional[datetime] = None
