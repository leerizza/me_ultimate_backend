"""
Unit Management Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.database import get_local_db
from app.models import Unit, UnitConversion
from app.schemas.unit import UnitCreate, UnitResponse, UnitConversionCreate, UnitConversionResponse
from app.dependencies import get_current_user

router = APIRouter()


@router.post("/", response_model=UnitResponse, status_code=status.HTTP_201_CREATED)
def create_unit(
    data: UnitCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Create new unit"""
    
    unit = Unit(
        name=data.name,
        symbol=data.symbol,
        is_base_unit=data.is_base_unit
    )
    db.add(unit)
    db.commit()
    db.refresh(unit)
    
    return unit


@router.get("/", response_model=List[UnitResponse])
def list_units(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_local_db)
):
    """List all units"""
    
    units = db.query(Unit).offset(skip).limit(limit).all()
    
    return units


@router.post("/conversions", response_model=UnitConversionResponse)
def create_conversion(
    data: UnitConversionCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Create unit conversion"""
    
    conversion = UnitConversion(
        ingredient_id=data.ingredient_id,
        from_unit_id=data.from_unit_id,
        to_unit_id=data.to_unit_id,
        multiplier=data.multiplier
    )
    db.add(conversion)
    db.commit()
    db.refresh(conversion)
    
    return conversion
