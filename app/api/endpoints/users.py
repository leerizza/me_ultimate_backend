"""
User Management Endpoints
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_local_db
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.utils.security import get_password_hash, verify_password
from app.dependencies import get_current_user

router = APIRouter()


@router.get("/", response_model=List[dict])  # Changed to dict to allow extra fields
def get_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_local_db),
    current_user: dict = Depends(get_current_user)
):
    """Get all users (Admin/Owner only)"""
    # Allow OWNER and ADMIN roles
    user_role = current_user.get("role")
    if user_role not in ["OWNER", "ADMIN"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions. Admin or Owner access required."
        )
    
    users = db.query(User).offset(skip).limit(limit).all()
    
    # Transform for frontend compatibility - return BOTH old and new field names
    result = []
    for user in users:
        user_dict = {
            "id": str(user.id),
            "organization_id": str(user.organization_id),
            "username": user.username,
            "name": user.name,
            "full_name": user.name,  # ← Add for frontend compatibility
            "role": user.role,
            "role_name": user.role,  # ← Add for display
            "email": user.email or "",
            "outlet_id": str(user.outlet_id) if user.outlet_id else None,
            "is_active": user.is_active,
            "created_at": user.created_at.isoformat() if user.created_at else None,
            "updated_at": user.updated_at.isoformat() if user.updated_at else None,
            "last_login": user.last_login.isoformat() if user.last_login else None
        }
        result.append(user_dict)
    
    return result


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    db: Session = Depends(get_local_db),
    current_user: dict = Depends(get_current_user)
):
    """Get user by ID"""
    # Convert current_user["user_id"] to int for comparison
    current_user_id = int(current_user.get("user_id", 0))
    user_role = current_user.get("role")
    
    # Allow OWNER, ADMIN, or self
    if user_role not in ["OWNER", "ADMIN"] and current_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return user


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_local_db),
    current_user: dict = Depends(get_current_user)
):
    """Create new user (Admin/Owner only)"""
    user_role = current_user.get("role")
    if user_role not in ["OWNER", "ADMIN"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions. Admin or Owner access required."
        )
    
    # Check if username already exists
    existing_user = db.query(User).filter(User.username == user_data.username).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists"
        )
    
    # Get organization_id from current user
    org_id = current_user.get("organization_id")
    
    # Create new user
    new_user = User(
        username=user_data.username,
        password_hash=get_password_hash(user_data.password),
        name=user_data.name,  # Changed from full_name
        role=user_data.role,
        email=user_data.email,
        organization_id=org_id,
        is_active=user_data.is_active if hasattr(user_data, 'is_active') else True
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_local_db),
    current_user: dict = Depends(get_current_user)
):
    """Update user (Admin/Owner or self)"""
    current_user_id = int(current_user.get("user_id", 0))
    user_role = current_user.get("role")
    
    # Allow OWNER, ADMIN, or self
    if user_role not in ["OWNER", "ADMIN"] and current_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Update fields
    if user_data.name is not None:  # Changed from full_name
        user.name = user_data.name
    
    if user_data.email is not None:
        user.email = user_data.email
    
    # Only OWNER/ADMIN can change role and active status
    if user_role in ["OWNER", "ADMIN"]:
        if user_data.role is not None:
            user.role = user_data.role
        if user_data.is_active is not None:
            user.is_active = user_data.is_active
    
    # Update password if provided
    if user_data.password:
        user.password_hash = get_password_hash(user_data.password)
    
    db.commit()
    db.refresh(user)
    
    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: int,
    db: Session = Depends(get_local_db),
    current_user: dict = Depends(get_current_user)
):
    """Delete user (Admin/Owner only)"""
    user_role = current_user.get("role")
    if user_role not in ["OWNER", "ADMIN"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions. Admin or Owner access required."
        )
    
    current_user_id = int(current_user.get("user_id", 0))
    
    # Prevent deleting self
    if current_user_id == user_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete yourself"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    db.delete(user)
    db.commit()
    
    return None
