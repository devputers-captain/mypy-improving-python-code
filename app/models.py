from enum import Enum
from typing import TypedDict


class MembershipLevel(str, Enum):
    """Enum for membership levels"""
    BRONZE = "bronze"
    SILVER = "silver"
    GOLD = "gold"
    PLATINUM = "platinum"


class User(TypedDict):
    """Typed dictionary for User data"""
    id: int
    name: str
    membership_level: MembershipLevel
    email: str | None


class Product(TypedDict):
    """Typed dictionary for Product data"""
    id: int
    name: str
    price: float
    category: str
