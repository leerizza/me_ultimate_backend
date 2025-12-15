"""
Menu and Recipe schemas - Adapted for offline-first backend
"""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID
from decimal import Decimal


class RecipeItemBase(BaseModel):
    ingredient_id: UUID
    qty_needed: Decimal  # Renamed from qty
    unit_id: UUID


class RecipeItemCreate(RecipeItemBase):
    pass


class RecipeItemResponse(RecipeItemBase):
    id: UUID
    recipe_id: UUID
    ingredient_name: Optional[str] = None
    unit_symbol: Optional[str] = None
    ingredient_cost: Optional[Decimal] = None
    
    # Sync fields
    last_sync_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class RecipeBase(BaseModel):
    version: int = 1
    is_active: bool = True
    serving_size: Optional[str] = None
    notes: Optional[str] = None


class RecipeCreate(RecipeBase):
    menu_id: UUID
    items: List[RecipeItemCreate]


class RecipeResponse(RecipeBase):
    id: UUID
    menu_id: UUID
    created_at: datetime
    updated_at: datetime
    items: List[RecipeItemResponse] = []
    total_cost: Optional[Decimal] = None
    
    # Sync fields
    last_sync_at: Optional[datetime] = None
    sync_status: str = "SYNCED"
    
    class Config:
        from_attributes = True


class MenuBase(BaseModel):
    name: str
    category: Optional[str] = None
    selling_price: Decimal  # Renamed from price
    description: Optional[str] = None
    image_url: Optional[str] = None


class MenuCreate(MenuBase):
    recipe: Optional[RecipeCreate] = None


class MenuUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    selling_price: Optional[Decimal] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    is_active: Optional[bool] = None


class MenuResponse(MenuBase):
    id: UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime
    active_recipe: Optional[RecipeResponse] = None
    hpp: Optional[Decimal] = None
    profit_margin: Optional[Decimal] = None
    
    # Sync fields
    last_sync_at: Optional[datetime] = None
    sync_status: str = "SYNCED"
    is_deleted: bool = False
    version: int = 1
    
    class Config:
        from_attributes = True
