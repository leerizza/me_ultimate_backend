"""
Inventory Management Endpoints
Stock levels, movements, and adjustments
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.database import get_local_db
from app.models import InventoryStock, InventoryLedger, Ingredient, Outlet
from app.schemas.inventory import (
    InventoryStockResponse, 
    InventoryLedgerResponse,
    StockAdjustmentCreate
)
from app.dependencies import get_current_user

router = APIRouter()


@router.get("/stock", response_model=List[InventoryStockResponse])
def list_inventory_stock(
    outlet_id: UUID = None,
    skip: int = 0,
    limit: int = 100,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """List inventory stock levels"""
    
    query = db.query(InventoryStock).filter(
        InventoryStock.organization_id == current_user["organization_id"]
    )
    
    # Filter by outlet
    if outlet_id:
        query = query.filter(InventoryStock.outlet_id == outlet_id)
    elif current_user.get("outlet_id"):
        query = query.filter(InventoryStock.outlet_id == current_user["outlet_id"])
    
    stocks = query.offset(skip).limit(limit).all()
    
    return stocks


@router.get("/ledger", response_model=List[InventoryLedgerResponse])
def list_inventory_ledger(
    ingredient_id: UUID = None,
    outlet_id: UUID = None,
    skip: int = 0,
    limit: int = 100,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """List inventory movements"""
    
    query = db.query(InventoryLedger).filter(
        InventoryLedger.organization_id == current_user["organization_id"]
    )
    
    if ingredient_id:
        query = query.filter(InventoryLedger.ingredient_id == ingredient_id)
    
    if outlet_id:
        query = query.filter(InventoryLedger.outlet_id == outlet_id)
    elif current_user.get("outlet_id"):
        query = query.filter(InventoryLedger.outlet_id == current_user["outlet_id"])
    
    ledger = query.order_by(InventoryLedger.created_at.desc()).offset(skip).limit(limit).all()
    
    return ledger


@router.post("/adjust", status_code=status.HTTP_201_CREATED)
def adjust_stock(
    data: StockAdjustmentCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Adjust inventory stock (manual adjustment)"""
    
    # Get or create stock record
    stock = db.query(InventoryStock).filter(
        InventoryStock.organization_id == current_user["organization_id"],
        InventoryStock.outlet_id == data.outlet_id,
        InventoryStock.ingredient_id == data.ingredient_id
    ).first()
    
    if not stock:
        stock = InventoryStock(
            organization_id=current_user["organization_id"],
            outlet_id=data.outlet_id,
            ingredient_id=data.ingredient_id,
            unit_id=data.unit_id,
            qty_on_hand=0
        )
        db.add(stock)
        db.flush()
    
    # Update stock
    old_qty = stock.qty_on_hand
    stock.qty_on_hand += data.change_qty
    
    # Create ledger entry
    ledger = InventoryLedger(
        organization_id=current_user["organization_id"],
        outlet_id=data.outlet_id,
        ingredient_id=data.ingredient_id,
        change_qty=data.change_qty,
        source_type="ADJUSTMENT",
        unit_id=data.unit_id,
        remarks=data.remarks
    )
    db.add(ledger)
    
    db.commit()
    
    return {
        "message": "Stock adjusted successfully",
        "old_qty": old_qty,
        "change_qty": data.change_qty,
        "new_qty": stock.qty_on_hand
    }
