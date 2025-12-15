"""
Enhanced Security Module
Password hashing, JWT tokens, and Role-Based Access Control (RBAC)
"""
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from app.config import settings

# ============================================================================
# PASSWORD HASHING
# ============================================================================

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify password against hash
    
    Args:
        plain_password: Plain text password
        hashed_password: Hashed password from database
    
    Returns:
        True if password matches
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Hash password using bcrypt
    
    Args:
        password: Plain text password
    
    Returns:
        Hashed password
    
    Note:
        Bcrypt has a 72 byte limit, so we truncate if needed
    """
    # Bcrypt limitation: max 72 bytes
    if len(password.encode('utf-8')) > 72:
        password = password.encode('utf-8')[:72].decode('utf-8', errors='ignore')
    
    return pwd_context.hash(password)


def validate_password_strength(password: str) -> tuple[bool, str]:
    """
    Validate password meets minimum requirements
    
    Args:
        password: Password to validate
    
    Returns:
        (is_valid, error_message)
    """
    if len(password) < settings.MIN_PASSWORD_LENGTH:
        return False, f"Password must be at least {settings.MIN_PASSWORD_LENGTH} characters"
    
    if settings.REQUIRE_SPECIAL_CHAR:
        special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        if not any(char in special_chars for char in password):
            return False, "Password must contain at least one special character"
    
    return True, ""


# ============================================================================
# JWT TOKEN MANAGEMENT
# ============================================================================

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create JWT access token
    
    Args:
        data: Payload data (should include 'sub' for user_id)
        expires_delta: Token expiration time
    
    Returns:
        Encoded JWT token
    """
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire, "iat": datetime.utcnow()})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> Optional[dict]:
    """
    Decode JWT token
    
    Args:
        token: JWT token string
    
    Returns:
        Decoded payload or None if invalid
    """
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        return payload
    except JWTError:
        return None


def create_user_token(user_id: str, email: str, role: str, 
                     organization_id: str, outlet_id: Optional[str] = None) -> str:
    """
    Create token with standard user claims
    
    Args:
        user_id: User ID
        email: User email
        role: User role
        organization_id: Organization ID
        outlet_id: Outlet ID (optional)
    
    Returns:
        JWT token
    """
    token_data = {
        "sub": user_id,
        "email": email,
        "role": role,
        "organization_id": organization_id,
    }
    
    if outlet_id:
        token_data["outlet_id"] = outlet_id
    
    return create_access_token(token_data)


# ============================================================================
# ROLE-BASED ACCESS CONTROL (RBAC)
# ============================================================================

# Role hierarchy (higher number = more permissions)
ROLE_HIERARCHY = {
    "OWNER": 6,
    "ADMIN": 5,
    "CENTRAL_MANAGER": 4,
    "CENTRAL_STAFF": 3,
    "OUTLET_MANAGER": 2,
    "CASHIER": 1,
}


def get_role_level(role: str) -> int:
    """
    Get numeric level for role
    
    Args:
        role: Role name
    
    Returns:
        Role level (higher = more permissions)
    """
    return ROLE_HIERARCHY.get(role, 0)


def has_permission(user_role: str, required_role: str) -> bool:
    """
    Check if user role has required permission level
    
    Args:
        user_role: User's role
        required_role: Minimum required role
    
    Returns:
        True if user has permission
    """
    user_level = get_role_level(user_role)
    required_level = get_role_level(required_role)
    return user_level >= required_level


def check_permission(user_role: str, *allowed_roles: str) -> bool:
    """
    Check if user role is in list of allowed roles
    
    Args:
        user_role: User's role
        allowed_roles: List of allowed roles
    
    Returns:
        True if user role is allowed
    """
    if not allowed_roles:
        return True  # No restrictions
    
    return user_role in allowed_roles


# ============================================================================
# PERMISSION DECORATORS & HELPERS
# ============================================================================

class Permission:
    """Permission checking utilities"""
    
    @staticmethod
    def can_manage_organization(user_role: str) -> bool:
        """Can manage organization settings"""
        return user_role in ["OWNER", "ADMIN"]
    
    @staticmethod
    def can_manage_outlets(user_role: str) -> bool:
        """Can create/edit outlets"""
        return user_role in ["OWNER", "ADMIN", "CENTRAL_MANAGER"]
    
    @staticmethod
    def can_manage_users(user_role: str) -> bool:
        """Can create/edit users"""
        return user_role in ["OWNER", "ADMIN"]
    
    @staticmethod
    def can_approve_purchase_orders(user_role: str) -> bool:
        """Can approve purchase orders"""
        return user_role in ["OWNER", "ADMIN", "CENTRAL_MANAGER"]
    
    @staticmethod
    def can_manage_inventory(user_role: str) -> bool:
        """Can manage inventory (all outlets)"""
        return user_role in ["OWNER", "ADMIN", "CENTRAL_MANAGER", "CENTRAL_STAFF"]
    
    @staticmethod
    def can_manage_outlet_inventory(user_role: str) -> bool:
        """Can manage inventory (own outlet)"""
        return user_role in ["OWNER", "ADMIN", "CENTRAL_MANAGER", "CENTRAL_STAFF", "OUTLET_MANAGER"]
    
    @staticmethod
    def can_create_sales(user_role: str) -> bool:
        """Can create sales orders (POS)"""
        return user_role in ["OWNER", "ADMIN", "CENTRAL_MANAGER", "OUTLET_MANAGER", "CASHIER"]
    
    @staticmethod
    def can_void_sales(user_role: str) -> bool:
        """Can void/cancel sales orders"""
        return user_role in ["OWNER", "ADMIN", "OUTLET_MANAGER"]
    
    @staticmethod
    def can_view_analytics(user_role: str) -> bool:
        """Can view analytics and reports"""
        return user_role in ["OWNER", "ADMIN", "CENTRAL_MANAGER", "OUTLET_MANAGER"]
    
    @staticmethod
    def can_manage_menus(user_role: str) -> bool:
        """Can create/edit menus and recipes"""
        return user_role in ["OWNER", "ADMIN", "CENTRAL_MANAGER"]
    
    @staticmethod
    def can_approve_stock_requests(user_role: str) -> bool:
        """Can approve stock requests"""
        return user_role in ["OWNER", "ADMIN", "CENTRAL_MANAGER"]
    
    @staticmethod
    def can_approve_stock_opname(user_role: str) -> bool:
        """Can approve stock opname"""
        return user_role in ["OWNER", "ADMIN", "CENTRAL_MANAGER"]


# ============================================================================
# OUTLET ACCESS CONTROL
# ============================================================================

def can_access_outlet(user_outlet_id: Optional[str], target_outlet_id: str, 
                     user_role: str) -> bool:
    """
    Check if user can access specific outlet data
    
    Args:
        user_outlet_id: User's assigned outlet ID
        target_outlet_id: Outlet being accessed
        user_role: User's role
    
    Returns:
        True if user can access outlet
    """
    # Central roles can access all outlets
    if user_role in ["OWNER", "ADMIN", "CENTRAL_MANAGER", "CENTRAL_STAFF"]:
        return True
    
    # Outlet staff can only access their own outlet
    if user_outlet_id:
        return str(user_outlet_id) == str(target_outlet_id)
    
    return False


# ============================================================================
# SECURITY UTILITIES
# ============================================================================

def generate_random_password(length: int = 12) -> str:
    """
    Generate random password
    
    Args:
        length: Password length
    
    Returns:
        Random password
    """
    import secrets
    import string
    
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    return password


def mask_sensitive_data(data: str, visible_chars: int = 4) -> str:
    """
    Mask sensitive data (e.g., email, phone)
    
    Args:
        data: Sensitive string
        visible_chars: Number of characters to show
    
    Returns:
        Masked string
    """
    if len(data) <= visible_chars:
        return '*' * len(data)
    
    return data[:visible_chars] + '*' * (len(data) - visible_chars)


# ============================================================================
# EXPORT
# ============================================================================

__all__ = [
    # Password
    'verify_password',
    'get_password_hash',
    'validate_password_strength',
    'generate_random_password',
    
    # JWT
    'create_access_token',
    'decode_access_token',
    'create_user_token',
    
    # RBAC
    'get_role_level',
    'has_permission',
    'check_permission',
    'Permission',
    
    # Outlet Access
    'can_access_outlet',
    
    # Utilities
    'mask_sensitive_data',
]
