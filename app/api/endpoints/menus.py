"""
Menu & Recipe Management Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.database import get_local_db
from app.models import Menu, Recipe, RecipeItem
from app.schemas.menu import MenuCreate, MenuUpdate, MenuResponse, RecipeCreate, RecipeResponse
from app.dependencies import get_current_user, require_role

router = APIRouter()


@router.post("/", response_model=MenuResponse, status_code=status.HTTP_201_CREATED)
def create_menu(
    data: MenuCreate,
    current_user: dict = Depends(require_role("OWNER", "ADMIN", "CENTRAL_MANAGER")),
    db: Session = Depends(get_local_db)
):
    """Create new menu item"""
    
    menu = Menu(
        organization_id=current_user["organization_id"],
        name=data.name,
        category=data.category,
        price=data.price,
        description=data.description,
        image_url=data.image_url,
        is_active=True
    )
    db.add(menu)
    db.commit()
    db.refresh(menu)
    
    return menu


@router.get("/", response_model=List[MenuResponse])
def list_menus(
    category: str = None,
    is_active: bool = None,
    skip: int = 0,
    limit: int = 100,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """List all menus"""
    
    query = db.query(Menu).filter(
        Menu.organization_id == current_user["organization_id"],
        Menu.is_deleted == False
    )
    
    if category:
        query = query.filter(Menu.category == category)
    if is_active is not None:
        query = query.filter(Menu.is_active == is_active)
    
    menus = query.offset(skip).limit(limit).all()
    
    return menus


@router.get("/{menu_id}", response_model=MenuResponse)
def get_menu(
    menu_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_local_db)
):
    """Get menu by ID"""
    
    menu = db.query(Menu).filter(
        Menu.id == menu_id,
        Menu.organization_id == current_user["organization_id"],
        Menu.is_deleted == False
    ).first()
    
    if not menu:
        raise HTTPException(status_code=404, detail="Menu not found")
    
    return menu


@router.put("/{menu_id}", response_model=MenuResponse)
def update_menu(
    menu_id: UUID,
    data: MenuUpdate,
    current_user: dict = Depends(require_role("OWNER", "ADMIN", "CENTRAL_MANAGER")),
    db: Session = Depends(get_local_db)
):
    """Update menu"""
    
    menu = db.query(Menu).filter(
        Menu.id == menu_id,
        Menu.organization_id == current_user["organization_id"],
        Menu.is_deleted == False
    ).first()
    
    if not menu:
        raise HTTPException(status_code=404, detail="Menu not found")
    
    for key, value in data.dict(exclude_unset=True).items():
        setattr(menu, key, value)
    
    db.commit()
    db.refresh(menu)
    
    return menu


@router.post("/{menu_id}/recipes", response_model=RecipeResponse)
def create_recipe(
    menu_id: UUID,
    data: RecipeCreate,
    current_user: dict = Depends(require_role("OWNER", "ADMIN", "CENTRAL_MANAGER")),
    db: Session = Depends(get_local_db)
):
    """Create recipe for menu"""
    
    # Deactivate old recipes
    db.query(Recipe).filter(Recipe.menu_id == menu_id).update({"is_active": False})
    
    # Create new recipe
    recipe = Recipe(
        menu_id=menu_id,
        version=data.version or 1,
        is_active=True,
        notes=data.notes
    )
    db.add(recipe)
    db.flush()
    
    # Add recipe items
    for item_data in data.items:
        recipe_item = RecipeItem(
            recipe_id=recipe.id,
            ingredient_id=item_data.ingredient_id,
            qty=item_data.qty,
            unit_id=item_data.unit_id
        )
        db.add(recipe_item)
    
    db.commit()
    db.refresh(recipe)
    
    return recipe
