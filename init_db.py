#!/usr/bin/env python3
"""
Database Initialization Script
Initializes both PostgreSQL and SQLite databases
"""
import sys
import os

# Add app to path
sys.path.insert(0, os.path.dirname(__file__))

from app.database import init_db, test_connection, get_db_info
from app.config import settings, validate_config, print_config_summary

def main():
    print("=" * 80)
    print("MENU ENGINEERING - DATABASE INITIALIZATION")
    print("=" * 80)
    print()
    
    # Validate configuration
    print("Step 1: Validating configuration...")
    if not validate_config():
        print("❌ Configuration validation failed!")
        print("Please check your .env file")
        return False
    print()
    
    # Print configuration summary
    print_config_summary()
    print()
    
    # Initialize databases
    print("Step 2: Creating database tables...")
    try:
        if settings.OFFLINE_MODE:
            from app.database import init_local_db_only
            init_local_db_only()
            print("✓ SQLite database initialized (offline mode)")
        else:
            init_db()
            print("✓ Both PostgreSQL and SQLite databases initialized")
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        return False
    print()
    
    # Test connections
    print("Step 3: Testing database connections...")
    
    if not settings.OFFLINE_MODE:
        print("Testing PostgreSQL...")
        if test_connection(use_local=False):
            info = get_db_info(use_local=False)
            print(f"  Type: {info.get('type')}")
            print(f"  Tables: {info.get('tables')}")
        else:
            print("❌ PostgreSQL connection failed")
            return False
    
    print("Testing SQLite...")
    if test_connection(use_local=True):
        info = get_db_info(use_local=True)
        print(f"  Type: {info.get('type')}")
        print(f"  Path: {info.get('path')}")
        print(f"  Tables: {info.get('tables')}")
    else:
        print("❌ SQLite connection failed")
        return False
    
    print()
    print("=" * 80)
    print("✅ DATABASE INITIALIZATION COMPLETE!")
    print("=" * 80)
    print()
    print("Next steps:")
    print("1. Run the server: uvicorn app.main:app --reload --port 8000")
    print("2. Visit: http://localhost:8000/docs")
    print("3. Add your endpoint files to app/api/endpoints/")
    print()
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
