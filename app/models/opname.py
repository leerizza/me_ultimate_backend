"""
Stock Opname (Physical Inventory Count) Models
For periodic inventory verification and adjustment
"""
from sqlalchemy import Column, String, ForeignKey, DateTime, Numeric, Text
from app.models.base import GUID
from sqlalchemy.orm import relationship
import uuid

from app.models.base import Base, BaseModel
from app.models.enums import OpnameStatus


class StockOpname(Base, BaseModel):
    """
    Stock opname session
    Represents a physical inventory count
    """
    __tablename__ = "stock_opnames"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    organization_id = Column(GUID, ForeignKey('organizations.id', ondelete='CASCADE'), nullable=False)
    
    # Basic info
    opname_no = Column(String(100), nullable=False, unique=True)
    outlet_id = Column(GUID, ForeignKey('outlets.id'), nullable=False)
    
    # Status
    status = Column(String(50), nullable=False, default=OpnameStatus.DRAFT.value)
    
    # Dates
    scheduled_date = Column(DateTime(timezone=True), nullable=False)
    started_at = Column(DateTime(timezone=True))
    completed_at = Column(DateTime(timezone=True))
    approved_at = Column(DateTime(timezone=True))
    
    # People
    created_by = Column(GUID, ForeignKey('users.id'), nullable=False)
    counted_by = Column(GUID, ForeignKey('users.id'))
    approved_by = Column(GUID, ForeignKey('users.id'))
    
    # Notes
    notes = Column(Text)
    approval_notes = Column(Text)
    
    # Relationships
    outlet = relationship("Outlet")
    creator = relationship("User", foreign_keys=[created_by])
    counter = relationship("User", foreign_keys=[counted_by])
    approver = relationship("User", foreign_keys=[approved_by])
    items = relationship("StockOpnameItem", back_populates="opname", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<StockOpname {self.opname_no} ({self.status})>"


class StockOpnameItem(Base):
    """
    Individual item in stock opname
    Compares system qty vs physical count
    """
    __tablename__ = "stock_opname_items"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    opname_id = Column(GUID, ForeignKey('stock_opnames.id', ondelete='CASCADE'), nullable=False)
    
    # Ingredient
    ingredient_id = Column(GUID, ForeignKey('ingredients.id'), nullable=False)
    unit_id = Column(GUID, ForeignKey('units.id'), nullable=False)
    
    # Quantities
    system_qty = Column(Numeric(12, 4), nullable=False)  # From inventory_stock
    physical_qty = Column(Numeric(12, 4))  # Actual count
    difference = Column(Numeric(12, 4))  # physical - system
    
    # Valuation
    unit_cost = Column(Numeric(12, 2))
    total_difference_value = Column(Numeric(12, 2))  # difference * unit_cost
    
    # Notes
    notes = Column(Text)
    variance_reason = Column(String(255))  # WASTAGE, THEFT, COUNT_ERROR, etc.
    
    # Tracking
    counted_at = Column(DateTime(timezone=True))
    counted_by = Column(GUID, ForeignKey('users.id'))
    
    # Relationships
    opname = relationship("StockOpname", back_populates="items")
    ingredient = relationship("Ingredient")
    unit = relationship("Unit")
    counter = relationship("User")
    
    def __repr__(self):
        return f"<StockOpnameItem {self.ingredient_id} (diff: {self.difference})>"
    
    def calculate_difference(self):
        """Calculate difference between physical and system"""
        if self.physical_qty is not None and self.system_qty is not None:
            self.difference = self.physical_qty - self.system_qty
            if self.unit_cost:
                self.total_difference_value = self.difference * self.unit_cost
