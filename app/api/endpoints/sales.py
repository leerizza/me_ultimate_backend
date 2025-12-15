"""
Sales & POS Endpoints
Create and manage sales orders
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List
from datetime import datetime
from uuid import UUID

from app.database import get_local_db
from app.models import SalesOrder, SalesOrderItem, Menu, InventoryLedger, InventoryStock
from app.schemas.sales import SalesOrderCreate, SalesOrderResponse, SalesOrderListResponse
from app.dependencies import get_current_user
from app.config import settings

router = APIRouter()


@router.post("/", response_model=SalesOrderResponse, status_code=status.HTTP_201_CREATED)
def create_sale(
    data: SalesOrderCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Create new sales order (POS transaction)"""
    
    # Generate order number
    last_order = db.query(SalesOrder).order_by(desc(SalesOrder.created_at)).first()
    order_no = f"SO-{datetime.now().strftime('%Y%m%d')}-{(last_order.id if last_order else 0) + 1:04d}"
    
    # Calculate total - need to get menu prices first
    total_amount = 0
    for item in data.items:
        if item.price:
            total_amount += item.qty * item.price
        else:
            menu = db.query(Menu).filter(Menu.id == item.menu_id).first()
            if menu:
                total_amount += item.qty * menu.price
    
    # Create sales order
    sales_order = SalesOrder(
        organization_id=current_user["organization_id"],
        order_no=order_no,
        outlet_id=data.outlet_id or current_user.get("outlet_id"),
        user_id=current_user["user_id"],
        total_amount=total_amount,
        payment_method=data.payment_method,
        customer_name=data.customer_name,
        notes=data.notes
    )
    db.add(sales_order)
    db.flush()
    
    # Create items and update inventory
    for item_data in data.items:
        # Get menu
        menu = db.query(Menu).filter(Menu.id == item_data.menu_id).first()
        if not menu:
            raise HTTPException(status_code=404, detail=f"Menu {item_data.menu_id} not found")
        
        # Create sales item
        sales_item = SalesOrderItem(
            sales_order_id=sales_order.id,
            menu_id=item_data.menu_id,
            qty=item_data.qty,
            price_at_that_time=item_data.price or menu.price,
            total_item_amount=item_data.qty * (item_data.price or menu.price),
            notes=item_data.notes
        )
        db.add(sales_item)
        
        # TODO: Update inventory based on recipe
        # For now, just create ledger entry
        
    db.commit()
    db.refresh(sales_order)
    
    return sales_order


@router.get("/", response_model=List[SalesOrderListResponse])
def list_sales(
    skip: int = 0,
    limit: int = 100,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """List sales orders"""
    
    query = db.query(SalesOrder).filter(
        SalesOrder.organization_id == current_user["organization_id"],
        SalesOrder.is_deleted == False
    )
    
    # Filter by outlet if user is outlet staff
    if current_user.get("outlet_id"):
        query = query.filter(SalesOrder.outlet_id == current_user["outlet_id"])
    
    sales = query.order_by(desc(SalesOrder.created_at)).offset(skip).limit(limit).all()
    
    return sales


@router.get("/{order_id}", response_model=SalesOrderResponse)
def get_sale(
    order_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Get sales order by ID"""
    
    sale = db.query(SalesOrder).filter(
        SalesOrder.id == order_id,
        SalesOrder.organization_id == current_user["organization_id"],
        SalesOrder.is_deleted == False
    ).first()
    
    if not sale:
        raise HTTPException(status_code=404, detail="Sales order not found")
    
    return sale
