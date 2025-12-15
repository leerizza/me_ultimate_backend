from sqlalchemy import Column, String, ForeignKey, DateTime, Numeric
from app.models.base import GUID
from sqlalchemy.orm import relationship
import uuid

from app.models.base import Base, BaseModel

class InventoryStock(Base):
    __tablename__ = "inventory_stock"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    organization_id = Column(GUID, ForeignKey('organizations.id', ondelete='CASCADE'), nullable=False)
    outlet_id = Column(GUID, ForeignKey('outlets.id', ondelete='CASCADE'), nullable=False)
    ingredient_id = Column(GUID, ForeignKey('ingredients.id', ondelete='CASCADE'), nullable=False)
    qty_on_hand = Column(Numeric(12, 4), nullable=False, default=0)
    min_qty = Column(Numeric(12, 4), nullable=False, default=0)
    unit_id = Column(GUID, ForeignKey('units.id'), nullable=False)
    last_cost = Column(Numeric(12, 2))
    updated_at = Column(DateTime(timezone=True), server_default='now()', onupdate='now()')
    
    # Relationships
    outlet = relationship("Outlet", back_populates="inventory_stocks")
    ingredient = relationship("Ingredient", back_populates="inventory_stocks")
    unit = relationship("Unit")

class InventoryLedger(Base, BaseModel):
    __tablename__ = "inventory_ledger"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    organization_id = Column(GUID, ForeignKey('organizations.id', ondelete='CASCADE'), nullable=False)
    outlet_id = Column(GUID, ForeignKey('outlets.id', ondelete='CASCADE'), nullable=False)
    ingredient_id = Column(GUID, ForeignKey('ingredients.id', ondelete='CASCADE'), nullable=False)
    change_qty = Column(Numeric(12, 4), nullable=False)
    source_type = Column(String(50), nullable=False)
    source_id = Column(GUID)
    unit_id = Column(GUID, ForeignKey('units.id'), nullable=False)
    unit_cost = Column(Numeric(12, 2))
    total_cost = Column(Numeric(12, 2))
    remarks = Column(String)
