"""
Create comprehensive test data for Menu Engineering System
Includes: Organizations, Users, Outlets, Menus, Ingredients, Units, Recipes, Sales
"""
import asyncio
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.organization import Organization
from app.models.user import User
from app.models.outlet import Outlet
from app.models.menu import Menu, Recipe, RecipeItem
from app.models.ingredient import Ingredient
from app.models.unit import Unit
from app.models.sale import Sale, SaleItem
from app.core.security import get_password_hash
import uuid
from datetime import datetime, timedelta
import random

async def create_comprehensive_data():
    db = SessionLocal()
    
    try:
        print("🚀 Creating Comprehensive Test Data...")
        print("=" * 60)
        
        # 1. CREATE ORGANIZATION
        print("\n1️⃣ Creating Organization...")
        org = Organization(
            id=uuid.uuid4(),
            name="Warung Makan Sederhana",
            address="Jl. Sudirman No. 123, Jakarta Pusat",
            phone="+62 21 1234567",
            email="info@warungmakan.com"
        )
        db.add(org)
        db.commit()
        print(f"   ✓ Organization: {org.name}")
        
        # 2. CREATE USERS
        print("\n2️⃣ Creating Users...")
        users_data = [
            {"username": "admin", "password": "admin123", "full_name": "Admin User", "role": "ADMIN"},
            {"username": "manager", "password": "manager123", "full_name": "Manager User", "role": "MANAGER"},
            {"username": "staff", "password": "staff123", "full_name": "Staff User", "role": "STAFF"},
        ]
        
        users = {}
        for user_data in users_data:
            user = User(
                id=uuid.uuid4(),
                organization_id=org.id,
                username=user_data["username"],
                hashed_password=get_password_hash(user_data["password"]),
                full_name=user_data["full_name"],
                role=user_data["role"],
                is_active=True
            )
            db.add(user)
            users[user_data["role"]] = user
            print(f"   ✓ User: {user.username} ({user.role})")
        
        db.commit()
        
        # 3. CREATE OUTLETS
        print("\n3️⃣ Creating Outlets...")
        outlets_data = [
            {"name": "Outlet Senayan", "address": "Senayan City Mall, Jakarta", "phone": "+62 21 5551234"},
            {"name": "Outlet Kelapa Gading", "address": "Mall Kelapa Gading, Jakarta", "phone": "+62 21 4561234"},
            {"name": "Outlet BSD", "address": "BSD City, Tangerang", "phone": "+62 21 7891234"},
        ]
        
        outlets = []
        for outlet_data in outlets_data:
            outlet = Outlet(
                id=uuid.uuid4(),
                organization_id=org.id,
                **outlet_data
            )
            db.add(outlet)
            outlets.append(outlet)
            print(f"   ✓ Outlet: {outlet.name}")
        
        db.commit()
        
        # 4. CREATE UNITS
        print("\n4️⃣ Creating Units...")
        units_data = [
            {"name": "kg", "abbreviation": "kg"},
            {"name": "gram", "abbreviation": "g"},
            {"name": "liter", "abbreviation": "L"},
            {"name": "mililiter", "abbreviation": "ml"},
            {"name": "piece", "abbreviation": "pcs"},
            {"name": "portion", "abbreviation": "porsi"},
        ]
        
        units = {}
        for unit_data in units_data:
            unit = Unit(
                id=uuid.uuid4(),
                organization_id=org.id,
                **unit_data
            )
            db.add(unit)
            units[unit_data["abbreviation"]] = unit
            print(f"   ✓ Unit: {unit.name} ({unit.abbreviation})")
        
        db.commit()
        
        # 5. CREATE INGREDIENTS
        print("\n5️⃣ Creating Ingredients...")
        ingredients_data = [
            {"name": "Beras", "unit_id": units["kg"].id, "stock": 50.0, "min_stock": 10.0},
            {"name": "Mie", "unit_id": units["kg"].id, "stock": 20.0, "min_stock": 5.0},
            {"name": "Ayam", "unit_id": units["kg"].id, "stock": 15.0, "min_stock": 5.0},
            {"name": "Telur", "unit_id": units["pcs"].id, "stock": 100.0, "min_stock": 20.0},
            {"name": "Sayuran", "unit_id": units["kg"].id, "stock": 10.0, "min_stock": 3.0},
            {"name": "Teh", "unit_id": units["g"].id, "stock": 500.0, "min_stock": 100.0},
            {"name": "Gula", "unit_id": units["kg"].id, "stock": 10.0, "min_stock": 2.0},
            {"name": "Es Batu", "unit_id": units["kg"].id, "stock": 20.0, "min_stock": 5.0},
        ]
        
        ingredients = {}
        for ing_data in ingredients_data:
            ingredient = Ingredient(
                id=uuid.uuid4(),
                organization_id=org.id,
                **ing_data
            )
            db.add(ingredient)
            ingredients[ing_data["name"]] = ingredient
            print(f"   ✓ Ingredient: {ingredient.name} ({ingredient.stock} {units['kg'].abbreviation if ingredient.unit_id == units['kg'].id else 'pcs'})")
        
        db.commit()
        
        # 6. CREATE MENUS WITH RECIPES
        print("\n6️⃣ Creating Menus & Recipes...")
        menus_data = [
            {
                "name": "Nasi Goreng",
                "category": "Main Course",
                "selling_price": 15000,
                "description": "Nasi goreng spesial dengan telur",
                "recipe_items": [
                    {"ingredient": "Beras", "qty": 0.2},
                    {"ingredient": "Telur", "qty": 1},
                    {"ingredient": "Sayuran", "qty": 0.05},
                ]
            },
            {
                "name": "Mie Goreng",
                "category": "Main Course",
                "selling_price": 12000,
                "description": "Mie goreng pedas",
                "recipe_items": [
                    {"ingredient": "Mie", "qty": 0.15},
                    {"ingredient": "Telur", "qty": 1},
                    {"ingredient": "Sayuran", "qty": 0.05},
                ]
            },
            {
                "name": "Ayam Goreng",
                "category": "Main Course",
                "selling_price": 18000,
                "description": "Ayam goreng crispy",
                "recipe_items": [
                    {"ingredient": "Ayam", "qty": 0.25},
                ]
            },
            {
                "name": "Nasi Uduk",
                "category": "Main Course",
                "selling_price": 14000,
                "description": "Nasi uduk komplit",
                "recipe_items": [
                    {"ingredient": "Beras", "qty": 0.2},
                    {"ingredient": "Ayam", "qty": 0.1},
                    {"ingredient": "Telur", "qty": 1},
                ]
            },
            {
                "name": "Es Teh Manis",
                "category": "Beverages",
                "selling_price": 5000,
                "description": "Es teh manis segar",
                "recipe_items": [
                    {"ingredient": "Teh", "qty": 5},
                    {"ingredient": "Gula", "qty": 0.02},
                    {"ingredient": "Es Batu", "qty": 0.1},
                ]
            },
            {
                "name": "Es Jeruk",
                "category": "Beverages",
                "selling_price": 8000,
                "description": "Jus jeruk segar",
                "recipe_items": [
                    {"ingredient": "Gula", "qty": 0.015},
                    {"ingredient": "Es Batu", "qty": 0.1},
                ]
            },
        ]
        
        menus = []
        for menu_data in menus_data:
            # Create menu
            menu = Menu(
                id=uuid.uuid4(),
                organization_id=org.id,
                name=menu_data["name"],
                category=menu_data["category"],
                selling_price=menu_data["selling_price"],
                description=menu_data["description"]
            )
            db.add(menu)
            db.flush()
            
            # Create recipe
            recipe = Recipe(
                id=uuid.uuid4(),
                menu_id=menu.id,
                version=1,
                is_active=True,
                serving_size="1 porsi"
            )
            db.add(recipe)
            db.flush()
            
            # Create recipe items
            for item_data in menu_data["recipe_items"]:
                ing = ingredients[item_data["ingredient"]]
                recipe_item = RecipeItem(
                    id=uuid.uuid4(),
                    recipe_id=recipe.id,
                    ingredient_id=ing.id,
                    qty_needed=item_data["qty"],
                    unit_id=ing.unit_id
                )
                db.add(recipe_item)
            
            menus.append(menu)
            print(f"   ✓ Menu: {menu.name} - Rp {menu.selling_price:,} (with recipe)")
        
        db.commit()
        
        # 7. CREATE SALES
        print("\n7️⃣ Creating Sample Sales...")
        
        # Create sales for the past 7 days
        for days_ago in range(7):
            date = datetime.now() - timedelta(days=days_ago)
            
            # 3-8 sales per day
            num_sales = random.randint(3, 8)
            
            for _ in range(num_sales):
                # Random outlet
                outlet = random.choice(outlets)
                
                # Random customer
                customers = [None, "John Doe", "Jane Smith", "Budi", "Siti", "Ahmad"]
                customer = random.choice(customers)
                
                # Create sale
                sale = Sale(
                    id=uuid.uuid4(),
                    organization_id=org.id,
                    outlet_id=outlet.id,
                    order_no=f"SO-{date.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
                    customer_name=customer,
                    status="COMPLETED",
                    created_at=date
                )
                db.add(sale)
                db.flush()
                
                # Add 1-4 items per sale
                num_items = random.randint(1, 4)
                selected_menus = random.sample(menus, min(num_items, len(menus)))
                
                total = 0
                for menu in selected_menus:
                    qty = random.randint(1, 3)
                    subtotal = menu.selling_price * qty
                    total += subtotal
                    
                    sale_item = SaleItem(
                        id=uuid.uuid4(),
                        sale_id=sale.id,
                        menu_id=menu.id,
                        quantity=qty,
                        unit_price=menu.selling_price,
                        subtotal=subtotal
                    )
                    db.add(sale_item)
                
                sale.total_amount = total
        
        db.commit()
        
        total_sales = db.query(Sale).count()
        print(f"   ✓ Created {total_sales} sales transactions")
        
        # 8. SUMMARY
        print("\n" + "=" * 60)
        print("✅ COMPREHENSIVE TEST DATA CREATED!")
        print("=" * 60)
        print(f"\n📊 Summary:")
        print(f"   Organizations:  {db.query(Organization).count()}")
        print(f"   Users:          {db.query(User).count()}")
        print(f"   Outlets:        {db.query(Outlet).count()}")
        print(f"   Units:          {db.query(Unit).count()}")
        print(f"   Ingredients:    {db.query(Ingredient).count()}")
        print(f"   Menus:          {db.query(Menu).count()}")
        print(f"   Recipes:        {db.query(Recipe).count()}")
        print(f"   Sales:          {db.query(Sale).count()}")
        
        print(f"\n🔐 Login Credentials:")
        print(f"   Admin:    admin / admin123")
        print(f"   Manager:  manager / manager123")
        print(f"   Staff:    staff / staff123")
        
        print(f"\n🏪 Outlets:")
        for outlet in outlets:
            print(f"   - {outlet.name}")
        
        print(f"\n🍽️  Menus:")
        for menu in menus:
            print(f"   - {menu.name} ({menu.category}) - Rp {menu.selling_price:,}")
        
        print("\n✅ Ready to test the complete flow!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    asyncio.run(create_comprehensive_data())
