"""
Enhanced Configuration
Supports both Online (Supabase) and Offline (SQLite) modes
"""
from pydantic_settings import BaseSettings
from typing import List, Optional
import os


class Settings(BaseSettings):
    # ========================================================================
    # APPLICATION
    # ========================================================================
    APP_NAME: str = "Menu Engineering API"
    APP_ENV: str = "development"
    DEBUG: bool = True
    API_V1_PREFIX: str = "/api/v1"
    
    # ========================================================================
    # DATABASE - DUAL MODE
    # ========================================================================
    
    # PostgreSQL (Supabase) - For Cloud Sync
    DATABASE_URL: str
    
    # SQLite (Local) - For Offline Mode
    SQLITE_PATH: Optional[str] = None  # Default: data/local.db
    
    # Operation Mode
    OFFLINE_MODE: bool = False  # Set True for offline-only
    
    # ========================================================================
    # SUPABASE (Cloud Storage & Auth)
    # ========================================================================
    SUPABASE_URL: str
    SUPABASE_KEY: str
    SUPABASE_SERVICE_KEY: str
    
    # ========================================================================
    # AUTHENTICATION & SECURITY
    # ========================================================================
    
    # JWT Configuration
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Password Requirements
    MIN_PASSWORD_LENGTH: int = 8
    REQUIRE_SPECIAL_CHAR: bool = False
    
    # ========================================================================
    # OUTLET CONFIGURATION (For Offline Mode)
    # ========================================================================
    
    # Current Outlet ID (important for offline operation)
    OUTLET_ID: Optional[str] = None
    OUTLET_CODE: Optional[str] = None
    OUTLET_NAME: Optional[str] = None
    ORGANIZATION_ID: Optional[str] = None
    
    # ========================================================================
    # SYNC CONFIGURATION
    # ========================================================================
    
    # Sync Settings
    SYNC_ENABLED: bool = True
    SYNC_INTERVAL_SECONDS: int = 300  # 5 minutes
    SYNC_BATCH_SIZE: int = 100
    SYNC_MAX_RETRIES: int = 3
    
    # Sync Triggers
    SYNC_ON_OPNAME: bool = True  # Trigger sync after stock opname
    SYNC_ON_SALES: bool = False  # Don't sync every sale (batched)
    
    # ========================================================================
    # CORS
    # ========================================================================
    ALLOWED_ORIGINS: str = "http://localhost:3000,http://localhost:5173"
    
    @property
    def allowed_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",")]
    
    # ========================================================================
    # TIMEZONE
    # ========================================================================
    TIMEZONE: str = "Asia/Jakarta"
    
    # ========================================================================
    # FILE STORAGE
    # ========================================================================
    UPLOAD_DIR: str = "uploads"
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10 MB
    
    # ========================================================================
    # LOGGING
    # ========================================================================
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/app.log"
    
    # ========================================================================
    # BUSINESS RULES
    # ========================================================================
    
    # Inventory
    LOW_STOCK_THRESHOLD: float = 10.0
    REORDER_MULTIPLIER: float = 1.5
    
    # Sales
    ALLOW_NEGATIVE_INVENTORY: bool = False
    REQUIRE_CUSTOMER_NAME: bool = False
    
    # Menu Engineering
    POPULARITY_THRESHOLD: float = 1.0  # Multiplier of average
    PROFITABILITY_THRESHOLD: float = 1.0  # Multiplier of average
    
    # ========================================================================
    # VALIDATION
    # ========================================================================
    
    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "allow"  # Allow extra fields from .env
        
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Set default SQLite path if not provided
        if self.SQLITE_PATH is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
            self.SQLITE_PATH = os.path.join(base_dir, 'data', 'local.db')
    
    # ========================================================================
    # HELPER METHODS
    # ========================================================================
    
    @property
    def is_production(self) -> bool:
        """Check if running in production"""
        return self.APP_ENV.lower() == "production"
    
    @property
    def is_offline_mode(self) -> bool:
        """Check if running in offline mode"""
        return self.OFFLINE_MODE
    
    def get_database_url(self, prefer_local: bool = False) -> str:
        """
        Get appropriate database URL
        
        Args:
            prefer_local: If True, return SQLite path even if online
        
        Returns:
            Database connection string
        """
        if prefer_local or self.OFFLINE_MODE:
            return f'sqlite:///{self.SQLITE_PATH}'
        return self.DATABASE_URL
    
    def should_sync(self) -> bool:
        """Check if sync should be enabled"""
        return self.SYNC_ENABLED and not self.OFFLINE_MODE


# ============================================================================
# SINGLETON INSTANCE
# ============================================================================

settings = Settings()


# ============================================================================
# CONFIGURATION VALIDATION
# ============================================================================

def validate_config():
    """Validate configuration on startup"""
    errors = []
    
    # Check required fields
    if not settings.JWT_SECRET_KEY:
        errors.append("JWT_SECRET_KEY is required")
    
    if not settings.DATABASE_URL and not settings.OFFLINE_MODE:
        errors.append("DATABASE_URL is required when not in offline mode")
    
    if not settings.SUPABASE_URL and not settings.OFFLINE_MODE:
        errors.append("SUPABASE_URL is required when not in offline mode")
    
    # Check outlet configuration for offline mode
    if settings.OFFLINE_MODE and not settings.OUTLET_ID:
        errors.append("OUTLET_ID is required in offline mode")
    
    # Validate JWT secret length
    if len(settings.JWT_SECRET_KEY) < 32:
        errors.append("JWT_SECRET_KEY should be at least 32 characters")
    
    if errors:
        print("❌ Configuration Errors:")
        for error in errors:
            print(f"   • {error}")
        return False
    
    print("✓ Configuration validated successfully")
    return True


def print_config_summary():
    """Print configuration summary"""
    print("=" * 80)
    print("CONFIGURATION SUMMARY")
    print("=" * 80)
    print(f"App Name:          {settings.APP_NAME}")
    print(f"Environment:       {settings.APP_ENV}")
    print(f"Debug Mode:        {settings.DEBUG}")
    print(f"Offline Mode:      {settings.OFFLINE_MODE}")
    print(f"Timezone:          {settings.TIMEZONE}")
    print()
    print("Database:")
    print(f"  PostgreSQL:      {'Configured' if settings.DATABASE_URL else 'Not configured'}")
    print(f"  SQLite:          {settings.SQLITE_PATH}")
    print()
    print("Sync:")
    print(f"  Enabled:         {settings.SYNC_ENABLED}")
    print(f"  Interval:        {settings.SYNC_INTERVAL_SECONDS}s")
    print(f"  Batch Size:      {settings.SYNC_BATCH_SIZE}")
    print()
    if settings.OUTLET_ID:
        print("Outlet:")
        print(f"  ID:              {settings.OUTLET_ID}")
        print(f"  Code:            {settings.OUTLET_CODE or 'Not set'}")
    print("=" * 80)


# ============================================================================
# EXPORT
# ============================================================================

__all__ = [
    'Settings',
    'settings',
    'validate_config',
    'print_config_summary'
]
