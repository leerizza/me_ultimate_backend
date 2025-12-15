"""
Create test menu items
"""
import asyncio
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.menu import Menu
from app.models.organization import Organization
import uuid

async def create_test_menus():
    db = SessionLocal()
    
    try:
        # Get first organization
        org = db.query(Organization).first()
        if not org:
            print("❌ No organization found! Run create_test_data.py first")
            return
        
        print(f"Using organization: {org.name}")
        
        # Sample menus
        menus = [
            {
                "name": "Nasi Goreng",
                "description": "Nasi goreng spesial dengan telur",
                "price": 15000,
                "cost": 8000,
                "category": "Main Course",
                "is_active": True
            },
            {
                "name": "Mie Goreng",
                "description": "Mie goreng pedas",
                "price": 12000,
                "cost": 6000,
                "category": "Main Course",
                "is_active": True
            },
            {
                "name": "Nasi Uduk",
                "description": "Nasi uduk komplit",
                "price": 14000,
                "cost": 7000,
                "category": "Main Course",
                "is_active": True
            },
            {
                "name": "Ayam Goreng",
                "description": "Ayam goreng crispy",
                "price": 18000,
                "cost": 10000,
                "category": "Main Course",
                "is_active": True
            },
            {
                "name": "Ayam Bakar",
                "description": "Ayam bakar madu",
                "price": 20000,
                "cost": 11000,
                "category": "Main Course",
                "is_active": True
            },
            {
                "name": "Soto Ayam",
                "description": "Soto ayam kuning",
                "price": 13000,
                "cost": 6500,
                "category": "Main Course",
                "is_active": True
            },
            {
                "name": "Gado-gado",
                "description": "Gado-gado sayur segar",
                "price": 12000,
                "cost": 5000,
                "category": "Main Course",
                "is_active": True
            },
            {
                "name": "Es Teh Manis",
                "description": "Es teh manis segar",
                "price": 5000,
                "cost": 2000,
                "category": "Beverages",
                "is_active": True
            },
            {
                "name": "Es Jeruk",
                "description": "Jus jeruk segar",
                "price": 8000,
                "cost": 3000,
                "category": "Beverages",
                "is_active": True
            },
            {
                "name": "Es Teh Tawar",
                "description": "Es teh tawar",
                "price": 3000,
                "cost": 1000,
                "category": "Beverages",
                "is_active": True
            },
            {
                "name": "Kopi Hitam",
                "description": "Kopi hitam panas",
                "price": 6000,
                "cost": 2500,
                "category": "Beverages",
                "is_active": True
            },
            {
                "name": "Jus Alpukat",
                "description": "Jus alpukat coklat",
                "price": 12000,
                "cost": 5000,
                "category": "Beverages",
                "is_active": True
            },
            {
                "name": "Kerupuk",
                "description": "Kerupuk udang",
                "price": 2000,
                "cost": 1000,
                "category": "Snacks",
                "is_active": True
            },
            {
                "name": "Sambal",
                "description": "Sambal extra",
                "price": 2000,
                "cost": 500,
                "category": "Extras",
                "is_active": True
            },
            {
                "name": "Nasi Putih",
                "description": "Nasi putih extra",
                "price": 5000,
                "cost": 2000,
                "category": "Extras",
                "is_active": True
            }
        ]
        
        created_count = 0
        
        for menu_data in menus:
            # Check if menu already exists
            existing = db.query(Menu).filter(Menu.name == menu_data["name"]).first()
            if existing:
                print(f"⏭️  Menu '{menu_data['name']}' already exists, skipping...")
                continue
            
            # Create menu
            menu = Menu(
                id=uuid.uuid4(),
                organization_id=org.id,
                **menu_data
            )
            db.add(menu)
            created_count += 1
            print(f"✓ Created menu: {menu_data['name']} - Rp {menu_data['price']:,}")
        
        db.commit()
        
        print(f"\n✅ Created {created_count} new menus!")
        print(f"📊 Total menus in database: {db.query(Menu).count()}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    asyncio.run(create_test_menus())
