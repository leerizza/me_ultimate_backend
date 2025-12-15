"""
Outlet Management Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.database import get_local_db
from app.models import Outlet
from app.schemas.outlet import OutletCreate, OutletUpdate, OutletResponse
from app.dependencies import get_current_user, require_role

router = APIRouter()


@router.post("/", response_model=OutletResponse, status_code=status.HTTP_201_CREATED)
def create_outlet(
    data: OutletCreate,
    current_user: dict = Depends(require_role("OWNER", "ADMIN")),
    db: Session = Depends(get_local_db)
):
    """Create new outlet"""
    
    outlet = Outlet(
        organization_id=current_user["organization_id"],
        name=data.name,
        code=data.code,
        type=data.type,
        address=data.address,
        phone=data.phone,
        is_active=True
    )
    db.add(outlet)
    db.commit()
    db.refresh(outlet)
    
    return outlet


@router.get("/", response_model=List[OutletResponse])
def list_outlets(
    is_active: bool = None,
    skip: int = 0,
    limit: int = 100,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """List all outlets"""
    
    query = db.query(Outlet).filter(
        Outlet.organization_id == current_user["organization_id"],
        Outlet.is_deleted == False
    )
    
    if is_active is not None:
        query = query.filter(Outlet.is_active == is_active)
    
    outlets = query.offset(skip).limit(limit).all()
    
    return outlets


@router.get("/{outlet_id}", response_model=OutletResponse)
def get_outlet(
    outlet_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Get outlet by ID"""
    
    outlet = db.query(Outlet).filter(
        Outlet.id == outlet_id,
        Outlet.organization_id == current_user["organization_id"],
        Outlet.is_deleted == False
    ).first()
    
    if not outlet:
        raise HTTPException(status_code=404, detail="Outlet not found")
    
    return outlet


@router.put("/{outlet_id}", response_model=OutletResponse)
def update_outlet(
    outlet_id: UUID,
    data: OutletUpdate,
    current_user: dict = Depends(require_role("OWNER", "ADMIN")),
    db: Session = Depends(get_local_db)
):
    """Update outlet"""
    
    outlet = db.query(Outlet).filter(
        Outlet.id == outlet_id,
        Outlet.organization_id == current_user["organization_id"],
        Outlet.is_deleted == False
    ).first()
    
    if not outlet:
        raise HTTPException(status_code=404, detail="Outlet not found")
    
    for key, value in data.dict(exclude_unset=True).items():
        setattr(outlet, key, value)
    
    db.commit()
    db.refresh(outlet)
    
    return outlet
