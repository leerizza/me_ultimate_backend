"""
Complete models package initialization
All models with enhanced BaseModel support
"""

# Base
from app.models.base import Base, BaseModel, BaseModelNoSync, TimestampMixin, SoftDeleteMixin, SyncMixin

# Enums
from app.models.enums import (
    UserRole, OutletType, PurchaseOrderStatus,
    StockTransferStatus, StockRequestStatus,
    InventorySourceType, PaymentMethod,
    SubscriptionTier, SubscriptionStatus, InvoiceStatus,
    SyncStatus, SyncPriority, SyncOperation,
    OpnameStatus
)

# Core models
from app.models.user import User
from app.models.organization import Organization
from app.models.outlet import Outlet

# Inventory models
from app.models.ingredient import Ingredient
from app.models.inventory import InventoryStock, InventoryLedger
from app.models.unit import Unit, UnitConversion

# Menu models
from app.models.menu import Menu, Recipe, RecipeItem

# Sales models
from app.models.sales import SalesOrder, SalesOrderItem

# Purchasing models
from app.models.supplier import Supplier
from app.models.purchase_order import PurchaseOrder, PurchaseOrderItem

# Stock management
from app.models.stock_transfer import StockTransfer, StockTransferItem
from app.models.stock_request import StockRequest, StockRequestItem
from app.models.opname import StockOpname, StockOpnameItem

# Subscription models
from app.models.subscription import Subscription, Invoice, UsageTracking

# Sync models
from app.models.sync import SyncQueue, SyncLog, SyncConflict, SyncSession

__all__ = [
    # Base
    "Base", "BaseModel", "BaseModelNoSync",
    "TimestampMixin", "SoftDeleteMixin", "SyncMixin",
    
    # Enums
    "UserRole", "OutletType", "PurchaseOrderStatus",
    "StockTransferStatus", "StockRequestStatus",
    "InventorySourceType", "PaymentMethod",
    "SubscriptionTier", "SubscriptionStatus", "InvoiceStatus",
    "SyncStatus", "SyncPriority", "SyncOperation",
    "OpnameStatus",
    
    # Core
    "User", "Organization", "Outlet",
    
    # Inventory
    "Ingredient", "InventoryStock", "InventoryLedger",
    "Unit", "UnitConversion",
    
    # Menu
    "Menu", "Recipe", "RecipeItem",
    
    # Sales
    "SalesOrder", "SalesOrderItem",
    
    # Purchasing
    "Supplier", "PurchaseOrder", "PurchaseOrderItem",
    
    # Stock Management
    "StockTransfer", "StockTransferItem",
    "StockRequest", "StockRequestItem",
    "StockOpname", "StockOpnameItem",
    
    # Subscription
    "Subscription", "Invoice", "UsageTracking",
    
    # Sync
    "SyncQueue", "SyncLog", "SyncConflict", "SyncSession",
]
