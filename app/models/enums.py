"""
Enums for type safety across the application
"""
from enum import Enum


class UserRole(str, Enum):
    """User roles with hierarchical permissions"""
    OWNER = "OWNER"
    ADMIN = "ADMIN"
    CENTRAL_MANAGER = "CENTRAL_MANAGER"
    CENTRAL_STAFF = "CENTRAL_STAFF"
    OUTLET_MANAGER = "OUTLET_MANAGER"
    CASHIER = "CASHIER"


class OutletType(str, Enum):
    """Outlet types"""
    CENTRAL = "CENTRAL"
    OUTLET = "OUTLET"


class PurchaseOrderStatus(str, Enum):
    """Purchase order statuses"""
    DRAFT = "DRAFT"
    ORDERED = "ORDERED"
    RECEIVED = "RECEIVED"
    CANCELLED = "CANCELLED"


class StockTransferStatus(str, Enum):
    """Stock transfer statuses"""
    DRAFT = "DRAFT"
    SHIPPED = "SHIPPED"
    RECEIVED = "RECEIVED"
    CANCELLED = "CANCELLED"


class StockRequestStatus(str, Enum):
    """Stock request statuses"""
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    FULFILLED = "FULFILLED"
    CANCELLED = "CANCELLED"


class InventorySourceType(str, Enum):
    """Inventory transaction source types"""
    PURCHASE = "PURCHASE"
    TRANSFER_IN = "TRANSFER_IN"
    TRANSFER_OUT = "TRANSFER_OUT"
    SALE = "SALE"
    ADJUSTMENT = "ADJUSTMENT"
    WASTAGE = "WASTAGE"
    OPNAME = "OPNAME"


class PaymentMethod(str, Enum):
    """Payment methods"""
    CASH = "CASH"
    CARD = "CARD"
    TRANSFER = "TRANSFER"
    QRIS = "QRIS"
    EWALLET = "EWALLET"


class SubscriptionTier(str, Enum):
    """Subscription tiers"""
    STARTER = "STARTER"
    PRO = "PRO"
    ENTERPRISE = "ENTERPRISE"


class SubscriptionStatus(str, Enum):
    """Subscription statuses"""
    TRIAL = "TRIAL"
    ACTIVE = "ACTIVE"
    CANCELLED = "CANCELLED"
    PAST_DUE = "PAST_DUE"


class InvoiceStatus(str, Enum):
    """Invoice statuses"""
    PAID = "PAID"
    UNPAID = "UNPAID"
    VOID = "VOID"


class SyncStatus(str, Enum):
    """Sync queue statuses"""
    PENDING = "PENDING"
    SYNCING = "SYNCING"
    SYNCED = "SYNCED"
    CONFLICT = "CONFLICT"
    FAILED = "FAILED"


class SyncPriority(str, Enum):
    """Sync priority levels"""
    HIGH = "HIGH"      # Sales, critical data
    NORMAL = "NORMAL"  # Regular operations
    LOW = "LOW"        # Bulk operations


class SyncOperation(str, Enum):
    """Sync operations"""
    INSERT = "INSERT"
    UPDATE = "UPDATE"
    DELETE = "DELETE"


class OpnameStatus(str, Enum):
    """Stock opname statuses"""
    DRAFT = "DRAFT"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    APPROVED = "APPROVED"
    CANCELLED = "CANCELLED"
