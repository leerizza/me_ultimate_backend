#!/usr/bin/env python3
"""
Simple Database Initialization Script
Creates all tables in SQLite
"""
import sys
import os

# Add app to path
sys.path.insert(0, os.path.dirname(__file__))

print("=" * 80)
print("DATABASE INITIALIZATION - SIMPLE VERSION")
print("=" * 80)
print()

# Step 1: Check SQLite path
print("Step 1: Checking SQLite database path...")
try:
    from app.config import settings
    sqlite_path = settings.SQLITE_PATH
    print(f"✓ SQLite path: {sqlite_path}")
    
    # Create data directory
    import os
    os.makedirs(os.path.dirname(sqlite_path), exist_ok=True)
    print(f"✓ Data directory ready")
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)

print()

# Step 2: Import all models
print("Step 2: Importing all models...")
try:
    from app.models import (
        User, Organization, Outlet, Ingredient, Supplier,
        Unit, UnitConversion, Menu, Recipe, RecipeItem,
        InventoryStock, InventoryLedger, SalesOrder, SalesOrderItem,
        PurchaseOrder, PurchaseOrderItem, StockTransfer, StockTransferItem,
        StockRequest, StockRequestItem, StockOpname, StockOpnameItem,
        Subscription, Invoice, UsageTracking,
        SyncQueue, SyncLog, SyncConflict, SyncSession
    )
    print("✓ All models imported successfully")
    print(f"  - User, Organization, Outlet")
    print(f"  - Ingredient, Supplier, Unit, UnitConversion")
    print(f"  - Menu, Recipe, RecipeItem")
    print(f"  - InventoryStock, InventoryLedger")
    print(f"  - SalesOrder, SalesOrderItem")
    print(f"  - PurchaseOrder, PurchaseOrderItem")
    print(f"  - StockTransfer, StockTransferItem")
    print(f"  - StockRequest, StockRequestItem")
    print(f"  - StockOpname, StockOpnameItem")
    print(f"  - Subscription, Invoice, UsageTracking")
    print(f"  - SyncQueue, SyncLog, SyncConflict, SyncSession")
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)

print()

# Step 3: Create database engine and tables
print("Step 3: Creating database tables...")
try:
    from sqlalchemy import create_engine
    from app.models.base import Base
    
    # Create engine
    engine = create_engine(
        f'sqlite:///{sqlite_path}',
        connect_args={"check_same_thread": False},
        echo=True  # Show SQL commands
    )
    
    print(f"✓ Engine created")
    
    # Create all tables
    Base.metadata.create_all(bind=engine)
    
    print("✓ All tables created!")
    
except Exception as e:
    print(f"❌ Error creating tables: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print()

# Step 4: Verify tables
print("Step 4: Verifying tables...")
try:
    from sqlalchemy import inspect
    
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    
    print(f"✓ Found {len(tables)} tables:")
    for table in sorted(tables):
        print(f"  - {table}")
    
except Exception as e:
    print(f"❌ Error verifying: {e}")
    sys.exit(1)

print()
print("=" * 80)
print("✅ DATABASE INITIALIZATION COMPLETE!")
print("=" * 80)
print()
print("Next steps:")
print("1. Run: python create_test_data.py")
print("2. Run: uvicorn app.main:app --reload --port 8000")
print("3. Visit: http://localhost:8000/docs")
print()
