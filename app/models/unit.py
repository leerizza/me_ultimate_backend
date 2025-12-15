from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Numeric
from sqlalchemy.sql import func
from app.models.base import GUID
import uuid

from app.models.base import Base

class Unit(Base):
    __tablename__ = "units"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False)
    symbol = Column(String(20), nullable=False)
    is_base_unit = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime(timezone=True), default=func.now())

class UnitConversion(Base):
    __tablename__ = "unit_conversions"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    ingredient_id = Column(GUID, ForeignKey('ingredients.id', ondelete='CASCADE'))
    from_unit_id = Column(GUID, ForeignKey('units.id'), nullable=False)
    to_unit_id = Column(GUID, ForeignKey('units.id'), nullable=False)
    multiplier = Column(Numeric(12, 6), nullable=False)
    created_at = Column(DateTime(timezone=True), default=func.now())
