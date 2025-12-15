"""
Enhanced Database Configuration
Supports DUAL MODE: PostgreSQL (Supabase) + SQLite (offline)
"""
from sqlalchemy import create_engine, event
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import settings
import os

# ============================================================================
# POSTGRESQL (SUPABASE) - For Cloud Sync
# ============================================================================

# Create PostgreSQL engine
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=settings.DEBUG,
    connect_args={
        "options": "-c timezone=Asia/Jakarta"
    }
)

# Set Jakarta timezone on connect
@event.listens_for(engine, "connect")
def set_timezone(dbapi_conn, connection_record):
    cursor = dbapi_conn.cursor()
    cursor.execute("SET timezone='Asia/Jakarta'")
    cursor.close()

# Session factory for PostgreSQL
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# ============================================================================
# SQLITE (LOCAL) - For Offline Mode
# ============================================================================

# Determine SQLite database path
if hasattr(settings, 'SQLITE_PATH'):
    sqlite_path = settings.SQLITE_PATH
else:
    # Default: data/local.db relative to project root
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    sqlite_path = os.path.join(base_dir, 'data', 'local.db')

# Ensure data directory exists
os.makedirs(os.path.dirname(sqlite_path), exist_ok=True)

# Create SQLite engine
local_engine = create_engine(
    f'sqlite:///{sqlite_path}',
    connect_args={"check_same_thread": False},
    echo=settings.DEBUG
)

# Session factory for SQLite
LocalSession = sessionmaker(autocommit=False, autoflush=False, bind=local_engine)


# ============================================================================
# BASE MODEL
# ============================================================================

# Shared Base class for models
Base = declarative_base()


# ============================================================================
# DATABASE DEPENDENCIES
# ============================================================================

def get_db():
    """
    Get PostgreSQL database session (Supabase)
    Use for: API endpoints, cloud sync operations
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_local_db():
    """
    Get SQLite database session (Local)
    Use for: Offline operations, POS transactions, local queries
    """
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()


# ============================================================================
# DATABASE INITIALIZATION
# ============================================================================

def init_db():
    """Initialize database tables"""
    # Import all models to register them
    from app.models import (
        User, Organization, Outlet, Ingredient, Supplier,
        Unit, UnitConversion, Menu, Recipe, RecipeItem,
        InventoryStock, InventoryLedger, SalesOrder, SalesOrderItem,
        PurchaseOrder, PurchaseOrderItem, StockTransfer, StockTransferItem,
        StockRequest, StockRequestItem, StockOpname, StockOpnameItem,
        Subscription, Invoice, UsageTracking,
        SyncQueue, SyncLog, SyncConflict, SyncSession
    )
    
    # Create all tables in PostgreSQL
    Base.metadata.create_all(bind=engine)
    print("✓ PostgreSQL tables created")
    
    # Create all tables in SQLite
    Base.metadata.create_all(bind=local_engine)
    print("✓ SQLite tables created")


def init_local_db_only():
    """Initialize only local SQLite database (for offline setup)"""
    from app.models import (
        User, Organization, Outlet, Ingredient, Supplier,
        Unit, UnitConversion, Menu, Recipe, RecipeItem,
        InventoryStock, InventoryLedger, SalesOrder, SalesOrderItem,
        PurchaseOrder, PurchaseOrderItem, StockTransfer, StockTransferItem,
        StockRequest, StockRequestItem, StockOpname, StockOpnameItem,
        SyncQueue, SyncLog, SyncConflict, SyncSession
    )
    
    Base.metadata.create_all(bind=local_engine)
    print("✓ Local SQLite database initialized")


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def test_connection(use_local=False):
    """Test database connection"""
    try:
        db_session = LocalSession() if use_local else SessionLocal()
        from sqlalchemy import text
        
        # Simple query to test connection
        result = db_session.execute(text("SELECT 1")).fetchone()
        
        db_type = "SQLite (Local)" if use_local else "PostgreSQL (Supabase)"
        print(f"✓ {db_type} connection successful")
        
        db_session.close()
        return True
    except Exception as e:
        db_type = "SQLite" if use_local else "PostgreSQL"
        print(f"✗ {db_type} connection failed: {e}")
        return False


def get_db_info(use_local=False):
    """Get database information"""
    try:
        db_session = LocalSession() if use_local else SessionLocal()
        from sqlalchemy import text, inspect
        
        info = {}
        
        if use_local:
            # SQLite info
            info['type'] = 'SQLite'
            info['path'] = sqlite_path
            info['size'] = os.path.getsize(sqlite_path) if os.path.exists(sqlite_path) else 0
        else:
            # PostgreSQL info
            result = db_session.execute(text("SELECT version()")).fetchone()
            info['type'] = 'PostgreSQL'
            info['version'] = result[0] if result else 'Unknown'
            
            # Get timezone
            tz_result = db_session.execute(text("SHOW timezone")).fetchone()
            info['timezone'] = tz_result[0] if tz_result else 'Unknown'
        
        # Get table count
        inspector = inspect(local_engine if use_local else engine)
        info['tables'] = len(inspector.get_table_names())
        
        db_session.close()
        return info
        
    except Exception as e:
        return {'error': str(e)}


# ============================================================================
# EXPORT
# ============================================================================

__all__ = [
    'Base',
    'engine',
    'local_engine',
    'SessionLocal',
    'LocalSession',
    'get_db',
    'get_local_db',
    'init_db',
    'init_local_db_only',
    'test_connection',
    'get_db_info'
]
