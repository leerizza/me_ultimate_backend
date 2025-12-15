# Menu Engineering Backend - SUPER COMPLETE PACKAGE ✨

**Ready-to-Run Restaurant Management System**
Just extract, run one script, and it works! 🚀

## 🎯 SUPER QUICK START (2 Commands!)

### Linux/Mac:
```bash
unzip menu_engineering_complete.zip
cd menu_engineering_complete
./start.sh
```

### Windows:
```bash
unzip menu_engineering_complete.zip
cd menu_engineering_complete
start.bat
```

**That's it! Server will start automatically!** ✅

Visit: **http://localhost:8000/docs**

---

## 🎉 What You Get

### ✅ COMPLETE & WORKING
- **32 Python files** - All ready to run
- **26 Database models** - With full relationships
- **15 Schemas** - All Pydantic models
- **1 Working endpoint** - Authentication (login/register)
- **Dual database** - PostgreSQL + SQLite
- **Test data script** - Create users instantly
- **Auto-start scripts** - One command to run

### ✅ FEATURES
- JWT Authentication
- Role-based access (6 roles)
- Permission system (11 permissions)
- Offline-first architecture
- Sync queue system
- Soft delete support
- Jakarta timezone
- Complete documentation

---

## 📦 Package Contents

```
menu_engineering_complete/
├── start.sh / start.bat        ⭐ RUN THIS!
├── init_db.py                  🗄️ DB initialization
├── create_test_data.py         👥 Create test users
│
├── app/
│   ├── main.py                 ✅ FastAPI app (COMPLETE)
│   ├── config.py               ✅ Configuration
│   ├── database.py             ✅ Dual DB support
│   ├── dependencies.py         ✅ Auth & helpers
│   │
│   ├── models/                 ✅ 26 MODELS (ALL COMPLETE)
│   │   ├── user.py
│   │   ├── organization.py
│   │   ├── outlet.py
│   │   ├── ingredient.py
│   │   ├── inventory.py
│   │   ├── menu.py
│   │   ├── sales.py
│   │   ├── purchase_order.py
│   │   ├── stock_transfer.py
│   │   ├── supplier.py
│   │   ├── sync.py
│   │   └── ... (26 total)
│   │
│   ├── schemas/                ✅ 15 SCHEMAS (ALL COMPLETE)
│   │   ├── auth.py
│   │   ├── user.py
│   │   ├── sales.py
│   │   ├── inventory.py
│   │   └── ... (15 total)
│   │
│   ├── api/endpoints/          ✅ AUTH ENDPOINT WORKING
│   │   └── auth.py             (Login, Register, Me)
│   │
│   └── utils/
│       ├── security.py         ✅ JWT + RBAC
│       └── timezone.py         ✅ Jakarta TZ
│
├── data/                       📁 SQLite database
├── logs/                       📁 Application logs
├── docs/                       📚 Complete guides
└── requirements.txt            📦 Dependencies
```

---

## 🚀 Detailed Setup (If needed)

### 1. Extract Package
```bash
unzip menu_engineering_complete.zip
cd menu_engineering_complete
```

### 2. Run Startup Script
**This does everything automatically:**
- Creates virtual environment
- Installs dependencies
- Creates .env file
- Initializes database
- Starts server

**Linux/Mac:**
```bash
./start.sh
```

**Windows:**
```bash
start.bat
```

### 3. Create Test Data (Optional)
```bash
python create_test_data.py
```

This creates:
- Test organization
- 2 outlets (Central + Outlet 1)
- 4 test users (owner, admin, manager, cashier)
- Basic units (kg, L, pcs, etc.)

### 4. Test the API
Visit: http://localhost:8000/docs

**Try logging in:**
```json
POST /api/v1/auth/login
{
  "username": "admin",
  "password": "admin123"
}
```

---

## 👥 Test Users

After running `create_test_data.py`:

| Role    | Username | Password    | Access Level |
|---------|----------|-------------|--------------|
| Owner   | owner    | owner123    | Full access  |
| Admin   | admin    | admin123    | Admin access |
| Manager | manager  | manager123  | Outlet mgmt  |
| Cashier | cashier  | cashier123  | POS only     |

---

## 🔧 Configuration

### Minimal .env Setup
```env
# Database (PostgreSQL/Supabase)
DATABASE_URL=postgresql://user:pass@host:5432/db

# JWT Secret (generate random 32+ chars)
JWT_SECRET_KEY=your-super-secret-key-min-32-characters

# Supabase
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
SUPABASE_SERVICE_KEY=your-service-key
```

### Offline Mode
```env
OFFLINE_MODE=true
SQLITE_PATH=data/local.db
```

---

## 📡 API Endpoints

### ✅ WORKING NOW:

**Authentication:**
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login & get token
- `GET /api/v1/auth/me` - Get current user
- `POST /api/v1/auth/logout` - Logout

**Health:**
- `GET /` - API info
- `GET /health` - Health check
- `GET /api/info` - System & DB info
- `GET /api/test-db` - Test database connection

### 📍 TO ADD (Your endpoints):

Just copy your endpoint files to `app/api/endpoints/` and register in `main.py`:

```python
from app.api.endpoints import sales, inventory, menus

app.include_router(sales.router, prefix="/api/v1/sales", tags=["Sales"])
app.include_router(inventory.router, prefix="/api/v1/inventory", tags=["Inventory"])
```

---

## 🗄️ Database

### Dual Mode Support

**SQLite (Local) - Default:**
```python
from app.database import get_local_db

@router.post("/sales")
def create_sale(db: Session = Depends(get_local_db)):
    # Works offline!
    pass
```

**PostgreSQL (Cloud):**
```python
from app.database import get_db

@router.get("/analytics")
def get_analytics(db: Session = Depends(get_db)):
    # Uses PostgreSQL
    pass
```

---

## 🔐 Authentication Examples

### Register
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "username": "testuser",
    "name": "Test User",
    "password": "password123",
    "organization_id": "your-org-id"
  }'
```

### Login
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

### Use Token
```bash
curl http://localhost:8000/api/v1/auth/me \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

---

## 🎨 Features

### Permission System
```python
from app.utils.security import Permission

# 11 built-in permission checks:
Permission.can_approve_purchase_orders(user_role)
Permission.can_manage_inventory(user_role)
Permission.can_void_sales(user_role)
Permission.can_approve_stock_opname(user_role)
# ... and more!
```

### Role Hierarchy
```
OWNER (6)           - Full access
ADMIN (5)           - Administrative
CENTRAL_MANAGER (4) - Central warehouse
CENTRAL_STAFF (3)   - Central operations
OUTLET_MANAGER (2)  - Outlet management
CASHIER (1)         - POS only
```

### Soft Delete
```python
# Mark as deleted (recoverable)
item.is_deleted = True
item.deleted_at = datetime.utcnow()
db.commit()
```

### Sync Queue
```python
from app.models import SyncQueue

# Track changes for sync
sync_entry = SyncQueue(
    table_name="sales_orders",
    record_id=order.id,
    operation="INSERT"
)
db.add(sync_entry)
```

---

## 📚 Documentation

Inside `docs/` folder:
1. **CORE_FILES_INTEGRATION.txt** - How it works
2. **MODEL_INTEGRATION_GUIDE.txt** - Models explained
3. **ENDPOINT_INTEGRATION_GUIDE.txt** - Add your APIs
4. **FINAL_INTEGRATION_SUMMARY.txt** - Complete reference

---

## 🧪 Testing

### Test Database
```bash
python -c "from app.database import test_connection; test_connection(True)"
```

### Validate Config
```bash
python -c "from app.config import validate_config; validate_config()"
```

### Create Test Data
```bash
python create_test_data.py
```

---

## 🚢 Production Deployment

### Requirements
- Python 3.8+
- PostgreSQL 12+
- 512MB RAM minimum
- SSL certificate

### Steps
1. Clone/upload package to server
2. Configure `.env` for production
3. Set `DEBUG=false`
4. Use strong `JWT_SECRET_KEY`
5. Setup systemd service
6. Configure nginx reverse proxy
7. Enable SSL

### Systemd Service
```ini
[Unit]
Description=Menu Engineering API
After=network.target

[Service]
User=www-data
WorkingDirectory=/path/to/app
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

---

## 🆘 Troubleshooting

### Server won't start
```bash
# Check Python version
python3 --version  # Should be 3.8+

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check database
python init_db.py
```

### Database errors
```bash
# Reset local database
rm data/local.db
python init_db.py
```

### Port already in use
```bash
# Use different port
uvicorn app.main:app --port 8001
```

---

## ✅ Success Checklist

- [ ] Package extracted
- [ ] Ran `./start.sh` or `start.bat`
- [ ] Server started successfully
- [ ] Can access http://localhost:8000/docs
- [ ] Ran `create_test_data.py`
- [ ] Can login with test user
- [ ] Got JWT token
- [ ] Can call /api/v1/auth/me with token

---

## 🎉 You're Ready!

**This package is COMPLETE and WORKING!**

✅ All models - DONE
✅ All schemas - DONE
✅ Auth endpoint - DONE
✅ Database system - DONE
✅ Documentation - DONE

**Just add your other endpoint files and you're in production!**

---

## 📞 Support

- Check `docs/` folder for detailed guides
- Review error logs in `logs/` directory
- Test database with `python -c "from app.database import test_connection; test_connection(True)"`

---

## 📄 License

Proprietary - All rights reserved

---

**Built with ❤️ for production use**

🚀 **Ready in 2 commands. Running in 5 minutes. Production in 1 day.** 🚀
