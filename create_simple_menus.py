"""
Create simple test menu items (without recipes)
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
        
        # Simple menus without recipes
        menus = [
            {
                "name": "Nasi Goreng",
                "description": "Nasi goreng spesial dengan telur",
                "selling_price": 15000,
                "category": "Main Course",
            },
            {
                "name": "Mie Goreng",
                "description": "Mie goreng pedas",
                "selling_price": 12000,
                "category": "Main Course",
            },
            {
                "name": "Nasi Uduk",
                "description": "Nasi uduk komplit",
                "selling_price": 14000,
                "category": "Main Course",
            },
            {
                "name": "Ayam Goreng",
                "description": "Ayam goreng crispy",
                "selling_price": 18000,
                "category": "Main Course",
            },
            {
                "name": "Ayam Bakar",
                "description": "Ayam bakar madu",
                "selling_price": 20000,
                "category": "Main Course",
            },
            {
                "name": "Soto Ayam",
                "description": "Soto ayam kuning",
                "selling_price": 13000,
                "category": "Main Course",
            },
            {
                "name": "Es Teh Manis",
                "description": "Es teh manis segar",
                "selling_price": 5000,
                "category": "Beverages",
            },
            {
                "name": "Es Jeruk",
                "description": "Jus jeruk segar",
                "selling_price": 8000,
                "category": "Beverages",
            },
            {
                "name": "Es Teh Tawar",
                "description": "Es teh tawar",
                "selling_price": 3000,
                "category": "Beverages",
            },
            {
                "name": "Kopi Hitam",
                "description": "Kopi hitam panas",
                "selling_price": 6000,
                "category": "Beverages",
            },
            {
                "name": "Jus Alpukat",
                "description": "Jus alpukat coklat",
                "selling_price": 12000,
                "category": "Beverages",
            },
            {
                "name": "Air Mineral",
                "description": "Air mineral dingin",
                "selling_price": 4000,
                "category": "Beverages",
            },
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
            print(f"✓ Created: {menu_data['name']} - Rp {menu_data['selling_price']:,}")
        
        db.commit()
        
        print(f"\n✅ Created {created_count} new menus!")
        print(f"📊 Total menus: {db.query(Menu).count()}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    asyncio.run(create_test_menus())
