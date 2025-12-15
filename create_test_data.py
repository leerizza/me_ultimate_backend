#!/usr/bin/env python3
"""
Create Test Data
Creates sample users, organizations, and basic data for testing
"""
import sys
import os
from datetime import datetime
import uuid

sys.path.insert(0, os.path.dirname(__file__))

from app.database import LocalSession
from app.models import User, Organization, Outlet, Unit
from app.utils.security import get_password_hash
from app.models.enums import UserRole

def create_test_data():
    print("=" * 80)
    print("CREATING TEST DATA")
    print("=" * 80)
    print()
    
    db = LocalSession()
    
    try:
        # Create organization
        print("Creating test organization...")
        org = Organization(
            name="Test Restaurant Group",
            slug="test-restaurant",
            subscription_tier="PRO",
            subscription_status="ACTIVE",
            max_outlets=10,
            max_menu_items=500,
            billing_email="billing@test-restaurant.com",
            phone="+62-21-1234567",
            address="Jl. Test No. 123, Jakarta"
        )
        db.add(org)
        db.flush()
        print(f"✓ Organization created: {org.name} (ID: {org.id})")
        
        # Create central outlet
        print("Creating central warehouse...")
        central = Outlet(
            organization_id=org.id,
            name="Central Warehouse",
            code="CENTRAL",
            type="CENTRAL",
            address="Jl. Central No. 1, Jakarta",
            phone="+62-21-1111111",
            is_active=True
        )
        db.add(central)
        db.flush()
        print(f"✓ Central outlet created: {central.name} (ID: {central.id})")
        
        # Create outlet 1
        print("Creating outlet 1...")
        outlet1 = Outlet(
            organization_id=org.id,
            name="Outlet Senayan",
            code="OUT001",
            type="OUTLET",
            address="Jl. Senayan No. 1, Jakarta",
            phone="+62-21-2222222",
            is_active=True
        )
        db.add(outlet1)
        db.flush()
        print(f"✓ Outlet 1 created: {outlet1.name} (ID: {outlet1.id})")
        
        # Create users
        print("Creating test users...")
        
        # Owner
        owner = User(
            organization_id=org.id,
            email="owner@test.com",
            username="owner",
            name="Owner User",
            password_hash=get_password_hash("owner123"),
            role=UserRole.OWNER.value,
            is_active=True
        )
        db.add(owner)
        print("✓ Owner created (username: owner, password: owner123)")
        
        # Admin
        admin = User(
            organization_id=org.id,
            email="admin@test.com",
            username="admin",
            name="Admin User",
            password_hash=get_password_hash("admin123"),
            role=UserRole.ADMIN.value,
            is_active=True
        )
        db.add(admin)
        print("✓ Admin created (username: admin, password: admin123)")
        
        # Manager
        manager = User(
            organization_id=org.id,
            outlet_id=outlet1.id,
            email="manager@test.com",
            username="manager",
            name="Manager User",
            password_hash=get_password_hash("manager123"),
            role=UserRole.OUTLET_MANAGER.value,
            is_active=True
        )
        db.add(manager)
        print("✓ Manager created (username: manager, password: manager123)")
        
        # Cashier
        cashier = User(
            organization_id=org.id,
            outlet_id=outlet1.id,
            email="cashier@test.com",
            username="cashier",
            name="Cashier User",
            password_hash=get_password_hash("cashier123"),
            role=UserRole.CASHIER.value,
            is_active=True
        )
        db.add(cashier)
        print("✓ Cashier created (username: cashier, password: cashier123)")
        
        # Create basic units
        print("Creating basic units...")
        units_data = [
            ("Kilogram", "kg", True),
            ("Gram", "g", False),
            ("Liter", "L", True),
            ("Milliliter", "mL", False),
            ("Piece", "pcs", True),
            ("Pack", "pack", False),
            ("Box", "box", False),
        ]
        
        for name, symbol, is_base in units_data:
            unit = Unit(name=name, symbol=symbol, is_base_unit=is_base)
            db.add(unit)
        print(f"✓ Created {len(units_data)} basic units")
        
        db.commit()
        
        print()
        print("=" * 80)
        print("✅ TEST DATA CREATED SUCCESSFULLY!")
        print("=" * 80)
        print()
        print("Test Users Created:")
        print("-" * 80)
        print("1. Owner    - username: owner    | password: owner123")
        print("2. Admin    - username: admin    | password: admin123")
        print("3. Manager  - username: manager  | password: manager123")
        print("4. Cashier  - username: cashier  | password: cashier123")
        print()
        print("Organization: Test Restaurant Group")
        print(f"Organization ID: {org.id}")
        print()
        print("Outlets:")
        print(f"- Central Warehouse (ID: {central.id})")
        print(f"- Outlet Senayan (ID: {outlet1.id})")
        print()
        print("Next steps:")
        print("1. Start server: ./start.sh (or start.bat on Windows)")
        print("2. Visit: http://localhost:8000/docs")
        print("3. Login with any test user above")
        print("=" * 80)
        
        return True
        
    except Exception as e:
        print(f"❌ Error creating test data: {e}")
        db.rollback()
        return False
    finally:
        db.close()

if __name__ == "__main__":
    success = create_test_data()
    sys.exit(0 if success else 1)
