from typing import Any

from fastapi import Depends, FastAPI, HTTPException

from app.dependencies import get_current_user, get_user_discount
from app.models import Product, User
from app.services import (
    calculate_discount,
    calculate_user_discount,
    format_price,
    get_user_info,
    process_bulk_discounts,
)

app = FastAPI(title="MyPy FastAPI Example - Type Safety Demo")


@app.get("/discounted-price/")
def discounted_price(
    price: float,
    discount: float = Depends(get_user_discount)
) -> dict[str, Any]:
    """Calculate discounted price
    
    MyPy benefit: Ensures correct types for price and discount parameters
    """
    final_price: float = calculate_discount(price, discount)
    return {
        "original_price": price,
        "discounted_price": final_price,
        "formatted": format_price(final_price)
    }


@app.get("/user-discount/")
def user_specific_discount(
    product_id: int,
    user: User = Depends(get_current_user)
) -> dict[str, Any]:
    """Calculate discount based on user membership
    
    MyPy benefit: Type checks that Product dict has all required fields
    """
    # Simulated product lookup
    product: Product = {
        "id": product_id,
        "name": "Sample Product",
        "price": 99.99,
        "category": "Electronics"
    }
    
    final_price: float = calculate_user_discount(user, product)
    
    return {
        "user": user["name"],
        "membership": user["membership_level"].value,
        "product": product["name"],
        "original_price": product["price"],
        "final_price": final_price,
        "formatted": format_price(final_price)
    }


@app.post("/bulk-discount/")
def bulk_discount(
    prices: list[float],
    discount: float
) -> dict[str, Any]:
    """Apply discount to multiple prices
    
    MyPy benefit: Ensures prices is a list of floats, not mixed types
    """
    if not prices:
        raise HTTPException(status_code=400, detail="Prices list cannot be empty")
    
    discounted_prices: list[float] = process_bulk_discounts(prices, discount)
    
    return {
        "original_prices": prices,
        "discounted_prices": discounted_prices,
        "total_savings": sum(prices) - sum(discounted_prices)
    }


@app.get("/user/{user_id}")
def get_user(user_id: int) -> dict[str, Any]:
    """Get user information
    
    MyPy benefit: Return type of get_user_info is Optional[User],
    forcing us to handle None case
    """
    user: User | None = get_user_info(user_id)
    
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "id": user["id"],
        "name": user["name"],
        "membership": user["membership_level"].value,
        "email": user["email"]
    }
