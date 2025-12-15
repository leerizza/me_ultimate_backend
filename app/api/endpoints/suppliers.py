"""
Supplier Management Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.database import get_local_db
from app.models import Supplier
from app.schemas.supplier import SupplierCreate, SupplierUpdate, SupplierResponse
from app.dependencies import get_current_user

router = APIRouter()


@router.post("/", response_model=SupplierResponse, status_code=status.HTTP_201_CREATED)
def create_supplier(
    data: SupplierCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Create new supplier"""
    
    supplier = Supplier(
        organization_id=current_user["organization_id"],
        name=data.name,
        contact_person=data.contact_person,
        phone=data.phone,
        email=data.email,
        address=data.address,
        is_active=True
    )
    db.add(supplier)
    db.commit()
    db.refresh(supplier)
    
    return supplier


@router.get("/", response_model=List[SupplierResponse])
def list_suppliers(
    is_active: bool = None,
    skip: int = 0,
    limit: int = 100,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """List all suppliers"""
    
    query = db.query(Supplier).filter(
        Supplier.organization_id == current_user["organization_id"],
        Supplier.is_deleted == False
    )
    
    if is_active is not None:
        query = query.filter(Supplier.is_active == is_active)
    
    suppliers = query.offset(skip).limit(limit).all()
    
    return suppliers


@router.get("/{supplier_id}", response_model=SupplierResponse)
def get_supplier(
    supplier_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Get supplier by ID"""
    
    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id,
        Supplier.organization_id == current_user["organization_id"],
        Supplier.is_deleted == False
    ).first()
    
    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")
    
    return supplier


@router.put("/{supplier_id}", response_model=SupplierResponse)
def update_supplier(
    supplier_id: UUID,
    data: SupplierUpdate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Update supplier"""
    
    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id,
        Supplier.organization_id == current_user["organization_id"],
        Supplier.is_deleted == False
    ).first()
    
    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")
    
    for key, value in data.dict(exclude_unset=True).items():
        setattr(supplier, key, value)
    
    db.commit()
    db.refresh(supplier)
    
    return supplier
