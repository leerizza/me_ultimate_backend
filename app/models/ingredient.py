from sqlalchemy import Column, String, Boolean, ForeignKey
from app.models.base import GUID
from sqlalchemy.orm import relationship
import uuid

from app.models.base import Base, BaseModel

class Ingredient(Base, BaseModel):
    __tablename__ = "ingredients"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    organization_id = Column(GUID, ForeignKey('organizations.id', ondelete='CASCADE'), nullable=False)
    name = Column(String(255), nullable=False)
    category = Column(String(100))
    sku = Column(String(100))
    base_unit_id = Column(GUID, ForeignKey('units.id'), nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)
    
    # Relationships
    organization = relationship("Organization", back_populates="ingredients")
    base_unit = relationship("Unit", foreign_keys=[base_unit_id])
    inventory_stocks = relationship("InventoryStock", back_populates="ingredient")
    recipe_items = relationship("RecipeItem", back_populates="ingredient")
