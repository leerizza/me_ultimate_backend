"""
Enhanced Dependencies
Authentication, Authorization, and Common Dependencies
"""
from fastapi import Depends, HTTPException, status, Query
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import Optional
from uuid import UUID

from app.database import get_db, get_local_db
from app.utils.security import decode_access_token, check_permission, Permission

# ============================================================================
# SECURITY SCHEME
# ============================================================================

security = HTTPBearer()


# ============================================================================
# AUTHENTICATION
# ============================================================================

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> dict:
    """
    Get current authenticated user from JWT token
    
    Returns:
        User data dict with:
        - user_id: User ID
        - organization_id: Organization ID
        - outlet_id: Outlet ID (optional)
        - role: User role
        - email: User email
    
    Raises:
        HTTPException: If token is invalid or missing required fields
    """
    token = credentials.credentials
    
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_id: str = payload.get("sub")
    organization_id: str = payload.get("organization_id")
    role: str = payload.get("role")
    
    if user_id is None or organization_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload",
        )
    
    return {
        "user_id": user_id,
        "organization_id": organization_id,
        "role": role,
        "email": payload.get("email"),
        "outlet_id": payload.get("outlet_id")
    }


def get_current_user_local(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_local_db)
) -> dict:
    """
    Get current user using local database (offline mode)
    Same as get_current_user but uses local DB
    """
    return get_current_user(credentials, db)


# ============================================================================
# AUTHORIZATION - ROLE-BASED
# ============================================================================

def require_role(*allowed_roles: str):
    """
    Dependency to check if user has required role
    
    Usage:
        @router.get("/admin-only")
        def admin_endpoint(
            current_user: dict = Depends(require_role("OWNER", "ADMIN"))
        ):
            ...
    
    Args:
        allowed_roles: One or more allowed roles
    
    Returns:
        Dependency function
    """
    def role_checker(current_user: dict = Depends(get_current_user)) -> dict:
        if current_user["role"] not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. Required role: {', '.join(allowed_roles)}"
            )
        return current_user
    return role_checker


def check_permission_dependency(permission_name: str):
    """
    Dependency to check specific permission
    
    Usage:
        @router.post("/purchase-orders/approve")
        def approve_po(
            current_user: dict = Depends(check_permission_dependency("can_approve_purchase_orders"))
        ):
            ...
    """
    def permission_checker(current_user: dict = Depends(get_current_user)) -> dict:
        user_role = current_user["role"]
        
        # Get permission check function
        permission_func = getattr(Permission, permission_name, None)
        if permission_func is None:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Unknown permission: {permission_name}"
            )
        
        # Check permission
        if not permission_func(user_role):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Insufficient permissions"
            )
        
        return current_user
    return permission_checker


# ============================================================================
# AUTHORIZATION - OUTLET-BASED
# ============================================================================

def verify_outlet_access(
    outlet_id: UUID,
    current_user: dict = Depends(get_current_user)
) -> dict:
    """
    Verify user has access to specific outlet
    
    Args:
        outlet_id: Outlet being accessed
        current_user: Current authenticated user
    
    Returns:
        Current user dict
    
    Raises:
        HTTPException: If user doesn't have access
    """
    from app.utils.security import can_access_outlet
    
    user_outlet_id = current_user.get("outlet_id")
    user_role = current_user["role"]
    
    if not can_access_outlet(user_outlet_id, str(outlet_id), user_role):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have access to this outlet"
        )
    
    return current_user


# ============================================================================
# ORGANIZATION CONTEXT
# ============================================================================

def get_organization_context(
    current_user: dict = Depends(get_current_user)
) -> UUID:
    """
    Get organization_id from current user
    
    Useful for filtering queries by organization
    
    Returns:
        Organization UUID
    """
    return UUID(current_user["organization_id"])


def get_outlet_context(
    current_user: dict = Depends(get_current_user)
) -> Optional[UUID]:
    """
    Get outlet_id from current user
    
    Returns:
        Outlet UUID or None if user is not assigned to outlet
    """
    outlet_id = current_user.get("outlet_id")
    return UUID(outlet_id) if outlet_id else None


# ============================================================================
# PAGINATION
# ============================================================================

class PaginationParams:
    """Common pagination parameters"""
    
    def __init__(
        self,
        skip: int = Query(0, ge=0, description="Number of records to skip"),
        limit: int = Query(100, ge=1, le=1000, description="Number of records to return")
    ):
        self.skip = skip
        self.limit = limit


def get_pagination() -> PaginationParams:
    """Dependency for pagination parameters"""
    return PaginationParams


# ============================================================================
# COMMON FILTERS
# ============================================================================

class DateRangeFilter:
    """Common date range filter"""
    
    def __init__(
        self,
        start_date: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
        end_date: Optional[str] = Query(None, description="End date (YYYY-MM-DD)")
    ):
        from datetime import datetime
        
        self.start_date = datetime.fromisoformat(start_date) if start_date else None
        self.end_date = datetime.fromisoformat(end_date) if end_date else None


def get_date_range() -> DateRangeFilter:
    """Dependency for date range filter"""
    return DateRangeFilter


# ============================================================================
# ADMIN-ONLY DEPENDENCIES
# ============================================================================

def require_admin(current_user: dict = Depends(get_current_user)) -> dict:
    """Shorthand for requiring OWNER or ADMIN role"""
    if current_user["role"] not in ["OWNER", "ADMIN"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return current_user


def require_central_access(current_user: dict = Depends(get_current_user)) -> dict:
    """Require central warehouse access"""
    allowed_roles = ["OWNER", "ADMIN", "CENTRAL_MANAGER", "CENTRAL_STAFF"]
    if current_user["role"] not in allowed_roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Central warehouse access required"
        )
    return current_user


def require_manager(current_user: dict = Depends(get_current_user)) -> dict:
    """Require manager level access"""
    allowed_roles = ["OWNER", "ADMIN", "CENTRAL_MANAGER", "OUTLET_MANAGER"]
    if current_user["role"] not in allowed_roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Manager access required"
        )
    return current_user


# ============================================================================
# DATABASE SELECTION (ONLINE/OFFLINE)
# ============================================================================

def get_db_session(prefer_local: bool = False):
    """
    Get database session based on preference
    
    Args:
        prefer_local: If True, use local DB even if online
    
    Returns:
        Database session dependency
    """
    from app.config import settings
    
    if prefer_local or settings.OFFLINE_MODE:
        return get_local_db
    return get_db


# ============================================================================
# EXPORT
# ============================================================================

__all__ = [
    # Authentication
    'security',
    'get_current_user',
    'get_current_user_local',
    
    # Authorization
    'require_role',
    'check_permission_dependency',
    'verify_outlet_access',
    
    # Context
    'get_organization_context',
    'get_outlet_context',
    
    # Common Dependencies
    'get_pagination',
    'PaginationParams',
    'get_date_range',
    'DateRangeFilter',
    
    # Shortcuts
    'require_admin',
    'require_central_access',
    'require_manager',
    
    # Database
    'get_db_session',
]
