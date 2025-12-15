#!/usr/bin/env python3
"""
Database Diagnostic Script
Check if database exists and what tables are in it
"""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

print("=" * 80)
print("DATABASE DIAGNOSTIC")
print("=" * 80)
print()

# Check config
print("1. Checking configuration...")
try:
    from app.config import settings
    print(f"   SQLite Path: {settings.SQLITE_PATH}")
    print(f"   Offline Mode: {settings.OFFLINE_MODE}")
    
    # Check if file exists
    if os.path.exists(settings.SQLITE_PATH):
        size = os.path.getsize(settings.SQLITE_PATH)
        print(f"   Database exists: YES ({size} bytes)")
    else:
        print(f"   Database exists: NO")
        print(f"   ❌ Database file not found!")
        print()
        print("Solution: Run 'python init_db_simple.py' first")
        sys.exit(1)
        
except Exception as e:
    print(f"   ❌ Error: {e}")
    sys.exit(1)

print()

# Check tables
print("2. Checking tables...")
try:
    from sqlalchemy import create_engine, inspect
    
    engine = create_engine(
        f'sqlite:///{settings.SQLITE_PATH}',
        connect_args={"check_same_thread": False}
    )
    
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    
    if len(tables) == 0:
        print(f"   ❌ No tables found!")
        print()
        print("Solution: Run 'python init_db_simple.py' to create tables")
        sys.exit(1)
    else:
        print(f"   ✓ Found {len(tables)} tables:")
        for table in sorted(tables):
            print(f"     - {table}")
            
except Exception as e:
    print(f"   ❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print()

# Test connection
print("3. Testing database connection...")
try:
    from app.database import LocalSession
    from sqlalchemy import text
    
    db = LocalSession()
    result = db.execute(text("SELECT 1")).fetchone()
    db.close()
    
    print(f"   ✓ Connection successful")
    
except Exception as e:
    print(f"   ❌ Error: {e}")
    sys.exit(1)

print()
print("=" * 80)
print("✅ DATABASE IS READY!")
print("=" * 80)
print()
print("You can now run:")
print("  python create_test_data.py")
print()
