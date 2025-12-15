"""
Sales/POS schemas
"""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID
from decimal import Decimal


class SalesOrderItemBase(BaseModel):
    menu_id: UUID
    qty: int
    price: Optional[Decimal] = None  # Optional, will use menu price if not provided
    notes: Optional[str] = None


class SalesOrderItemCreate(SalesOrderItemBase):
    pass


class SalesOrderItemResponse(SalesOrderItemBase):
    id: UUID
    sales_order_id: UUID
    unit_price: Decimal
    total_price: Decimal
    ingredient_usage_json: Optional[dict] = None
    modifier_json: Optional[dict] = None
    menu_name: Optional[str] = None
    
    # Transactional sync
    is_synced: bool = False
    synced_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class SalesOrderBase(BaseModel):
    outlet_id: Optional[UUID] = None
    payment_method: str  # CASH/CARD/QRIS
    customer_name: Optional[str] = None
    notes: Optional[str] = None


class SalesOrderCreate(SalesOrderBase):
    items: List[SalesOrderItemCreate]


class SalesOrderResponse(SalesOrderBase):
    id: UUID
    order_number: str  # Auto-generated
    cashier_id: UUID
    order_date: datetime
    total_amount: Decimal
    created_at: datetime
    
    # Transactional sync fields
    is_synced: bool = False
    synced_at: Optional[datetime] = None
    local_id: Optional[str] = None
    
    # Joined fields
    outlet_name: Optional[str] = None
    cashier_name: Optional[str] = None
    items: List[SalesOrderItemResponse] = []
    
    class Config:
        from_attributes = True


class SalesOrderListResponse(BaseModel):
    """Sales order for list view (without items)"""
    id: UUID
    order_no: str
    outlet_id: UUID
    user_id: UUID
    order_datetime: datetime
    total_amount: Decimal
    payment_method: Optional[str] = None
    customer_name: Optional[str] = None
    
    class Config:
        from_attributes = True


class MenuEngineeringItem(BaseModel):
    """Menu Engineering Analysis Result"""
    menu_id: UUID
    menu_name: str
    category: Optional[str] = None
    total_qty_sold: int
    total_revenue: Decimal
    avg_price: Decimal
    total_cost: Decimal
    total_profit: Decimal
    profit_margin: Decimal
    popularity_score: float
    profitability_score: float
    classification: str  # STAR, PLOWHORSE, PUZZLE, DOG
