"""
API Endpoints Package
"""
from app.api.endpoints import (
    auth,
    sales,
    inventory,
    menus,
    ingredients,
    suppliers,
    outlets,
    units
)

__all__ = [
    "auth",
    "sales",
    "inventory",
    "menus",
    "ingredients",
    "suppliers",
    "outlets",
    "units"
]
