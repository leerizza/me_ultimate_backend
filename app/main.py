"""
Menu Engineering API - Main Application
Offline-first Restaurant Management System
"""
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_local_db, get_db_info

# Import ALL endpoints
from app.api.endpoints import (
    auth,
    sales,
    inventory,
    menus,
    ingredients,
    suppliers,
    outlets,
    units,
    users
)

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    description="Offline-first Multi-outlet Restaurant Management System with Menu Engineering Analytics",
    version="1.0.0",
    debug=settings.DEBUG,
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware - FIX: Order matters!
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"],
    allow_headers=["*"],
)


# ============================================================================
# EXCEPTION HANDLERS
# ============================================================================

from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    """Handle HTTP exceptions properly"""
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle validation errors"""
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": exc.errors()}
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handle general exceptions"""
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error"}
    )


# ============================================================================
# HEALTH CHECK & INFO ENDPOINTS
# ============================================================================


@app.get("/", tags=["Root"])
def read_root():
    """Root endpoint - API information"""
    return {
        "app": settings.APP_NAME,
        "version": "1.0.0",
        "status": "running",
        "mode": "offline" if settings.OFFLINE_MODE else "online",
        "endpoints": {
            "docs": "/docs",
            "health": "/health",
            "auth": "/api/v1/auth",
            "sales": "/api/v1/sales",
            "inventory": "/api/v1/inventory",
            "menus": "/api/v1/menus",
            "ingredients": "/api/v1/ingredients",
            "suppliers": "/api/v1/suppliers",
            "outlets": "/api/v1/outlets",
            "units": "/api/v1/units"
        }
    }


@app.get("/health", tags=["Health"])
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "database": "operational"
    }


@app.get("/api/info", tags=["Info"])
def database_info():
    """Database and system information"""
    try:
        sqlite_info = get_db_info(use_local=True)
        
        info = {
            "system": {
                "app_name": settings.APP_NAME,
                "version": "1.0.0",
                "environment": settings.APP_ENV,
                "offline_mode": settings.OFFLINE_MODE
            },
            "database": {
                "sqlite": sqlite_info,
                "sync_enabled": settings.SYNC_ENABLED if hasattr(settings, 'SYNC_ENABLED') else False
            },
            "endpoints": {
                "total": 8,
                "authentication": "✅",
                "sales_pos": "✅",
                "inventory": "✅",
                "menus": "✅",
                "ingredients": "✅",
                "suppliers": "✅",
                "outlets": "✅",
                "units": "✅"
            }
        }
        
        # Add PostgreSQL info if not in offline mode
        if not settings.OFFLINE_MODE:
            try:
                pg_info = get_db_info(use_local=False)
                info["database"]["postgresql"] = pg_info
            except:
                info["database"]["postgresql"] = {"status": "not_configured"}
        
        return info
    except Exception as e:
        return {
            "error": str(e),
            "message": "Database info not available"
        }


@app.get("/api/test-db", tags=["Testing"])
def test_database(db: Session = Depends(get_local_db)):
    """Test database connection"""
    try:
        from sqlalchemy import text
        result = db.execute(text("SELECT 1")).fetchone()
        return {
            "status": "success",
            "message": "Database connection successful",
            "result": result[0] if result else None
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


# ============================================================================
# API ROUTERS - ALL REGISTERED!
# ============================================================================

# Authentication
app.include_router(
    auth.router,
    prefix="/api/v1/auth",
    tags=["🔐 Authentication"]
)

# Sales & POS
app.include_router(
    sales.router,
    prefix="/api/v1/sales",
    tags=["💰 Sales & POS"]
)

# Inventory
app.include_router(
    inventory.router,
    prefix="/api/v1/inventory",
    tags=["📦 Inventory"]
)

# Menus & Recipes
app.include_router(
    menus.router,
    prefix="/api/v1/menus",
    tags=["🍽️ Menus & Recipes"]
)

# Ingredients
app.include_router(
    ingredients.router,
    prefix="/api/v1/ingredients",
    tags=["🥘 Ingredients"]
)

# Suppliers
app.include_router(
    suppliers.router,
    prefix="/api/v1/suppliers",
    tags=["🏪 Suppliers"]
)

# Outlets
app.include_router(
    outlets.router,
    prefix="/api/v1/outlets",
    tags=["🏢 Outlets"]
)

# Units
app.include_router(
    units.router,
    prefix="/api/v1/units",
    tags=["📏 Units"]
)

# Users
app.include_router(
    users.router,
    prefix="/api/v1/users",
    tags=["👥 Users"]
)


# ============================================================================
# STARTUP & SHUTDOWN EVENTS
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """Run on application startup"""
    print("=" * 80)
    print(f"🚀 {settings.APP_NAME} - Starting Up")
    print("=" * 80)
    print(f"Environment: {settings.APP_ENV}")
    print(f"Offline Mode: {settings.OFFLINE_MODE}")
    print(f"Debug: {settings.DEBUG}")
    print("")
    print("✅ ALL ENDPOINTS REGISTERED:")
    print("  • Authentication (login, register)")
    print("  • Sales & POS (create orders)")
    print("  • Inventory (stock management)")
    print("  • Menus & Recipes")
    print("  • Ingredients")
    print("  • Suppliers")
    print("  • Outlets")
    print("  • Units")
    print("")
    print(f"📚 Docs: http://localhost:8000/docs")
    print("=" * 80)


@app.on_event("shutdown")
async def shutdown_event():
    """Run on application shutdown"""
    print("👋 Shutting down...")


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.exception_handler(404)
async def not_found_handler(request, exc):
    return {
        "error": "Not Found",
        "message": f"The endpoint {request.url.path} does not exist",
        "docs": "/docs"
    }


@app.exception_handler(500)
async def server_error_handler(request, exc):
    return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred",
        "detail": str(exc) if settings.DEBUG else "Contact administrator"
    }


# ============================================================================
# RUN
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
