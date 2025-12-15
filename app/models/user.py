"""
User Model - Enhanced with sync support
"""
from sqlalchemy import Column, String, Boolean, ForeignKey, DateTime
from app.models.base import GUID
from sqlalchemy.orm import relationship
import uuid

from app.models.base import Base, BaseModel
from app.models.enums import UserRole


class User(Base, BaseModel):
    __tablename__ = "users"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    organization_id = Column(GUID, ForeignKey('organizations.id', ondelete='CASCADE'), nullable=False)
    
    # Authentication
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)  # Added for login
    password_hash = Column(String(255), nullable=False)  # Added for auth
    
    # Profile
    name = Column(String(255), nullable=False)
    role = Column(String(50), nullable=False, default=UserRole.CASHIER.value)
    
    # Assignment
    outlet_id = Column(GUID, ForeignKey('outlets.id'))
    
    # Status
    is_active = Column(Boolean, nullable=False, default=True)
    last_login = Column(DateTime(timezone=True))
    
    # Relationships
    organization = relationship("Organization", back_populates="users")
    outlet = relationship("Outlet", foreign_keys=[outlet_id])
    
    def __repr__(self):
        return f"<User {self.username} ({self.role})>"
    
    @property
    def role_enum(self):
        """Get role as enum"""
        return UserRole(self.role)
    
    def has_permission(self, required_role: UserRole) -> bool:
        """Check if user has required permission level"""
        role_hierarchy = {
            UserRole.OWNER: 6,
            UserRole.ADMIN: 5,
            UserRole.CENTRAL_MANAGER: 4,
            UserRole.CENTRAL_STAFF: 3,
            UserRole.OUTLET_MANAGER: 2,
            UserRole.CASHIER: 1,
        }
        user_level = role_hierarchy.get(self.role_enum, 0)
        required_level = role_hierarchy.get(required_role, 0)
        return user_level >= required_level
