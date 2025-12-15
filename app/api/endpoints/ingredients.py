"""
Ingredient Management Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.database import get_local_db
from app.models import Ingredient
from app.schemas.ingredient import IngredientCreate, IngredientUpdate, IngredientResponse
from app.dependencies import get_current_user

router = APIRouter()


@router.post("/", response_model=IngredientResponse, status_code=status.HTTP_201_CREATED)
def create_ingredient(
    data: IngredientCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Create new ingredient"""
    
    ingredient = Ingredient(
        organization_id=current_user["organization_id"],
        name=data.name,
        category=data.category,
        sku=data.sku,
        base_unit_id=data.base_unit_id,
        is_active=True
    )
    db.add(ingredient)
    db.commit()
    db.refresh(ingredient)
    
    return ingredient


@router.get("/", response_model=List[IngredientResponse])
def list_ingredients(
    category: str = None,
    is_active: bool = None,
    skip: int = 0,
    limit: int = 100,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """List all ingredients"""
    
    query = db.query(Ingredient).filter(
        Ingredient.organization_id == current_user["organization_id"],
        Ingredient.is_deleted == False
    )
    
    if category:
        query = query.filter(Ingredient.category == category)
    if is_active is not None:
        query = query.filter(Ingredient.is_active == is_active)
    
    ingredients = query.offset(skip).limit(limit).all()
    
    return ingredients


@router.get("/{ingredient_id}", response_model=IngredientResponse)
def get_ingredient(
    ingredient_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Get ingredient by ID"""
    
    ingredient = db.query(Ingredient).filter(
        Ingredient.id == ingredient_id,
        Ingredient.organization_id == current_user["organization_id"],
        Ingredient.is_deleted == False
    ).first()
    
    if not ingredient:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    
    return ingredient


@router.put("/{ingredient_id}", response_model=IngredientResponse)
def update_ingredient(
    ingredient_id: UUID,
    data: IngredientUpdate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Update ingredient"""
    
    ingredient = db.query(Ingredient).filter(
        Ingredient.id == ingredient_id,
        Ingredient.organization_id == current_user["organization_id"],
        Ingredient.is_deleted == False
    ).first()
    
    if not ingredient:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    
    for key, value in data.dict(exclude_unset=True).items():
        setattr(ingredient, key, value)
    
    db.commit()
    db.refresh(ingredient)
    
    return ingredient


@router.delete("/{ingredient_id}")
def delete_ingredient(
    ingredient_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Soft delete ingredient"""
    
    ingredient = db.query(Ingredient).filter(
        Ingredient.id == ingredient_id,
        Ingredient.organization_id == current_user["organization_id"]
    ).first()
    
    if not ingredient:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    
    ingredient.is_deleted = True
    db.commit()
    
    return {"message": "Ingredient deleted successfully"}
