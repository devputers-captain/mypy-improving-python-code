from app.models import MembershipLevel, Product, User


def calculate_discount(price: float, discount: float) -> float:
    """Apply discount and return final price"""
    if discount < 0 or discount > 1:
        raise ValueError("Discount must be between 0 and 1")
    return price * (1 - discount)


def get_membership_discount(membership: MembershipLevel) -> float:
    """Get discount rate based on membership level
    
    MyPy benefit: Catches if wrong type is passed instead of MembershipLevel
    """
    discount_map: dict[MembershipLevel, float] = {
        MembershipLevel.BRONZE: 0.05,
        MembershipLevel.SILVER: 0.10,
        MembershipLevel.GOLD: 0.15,
        MembershipLevel.PLATINUM: 0.20,
    }
    return discount_map[membership]


def calculate_user_discount(user: User, product: Product) -> float:
    """Calculate final price for a user based on their membership
    
    MyPy benefit: Ensures correct User and Product types are passed
    """
    base_price: float = product["price"]
    discount: float = get_membership_discount(user["membership_level"])
    return calculate_discount(base_price, discount)


def process_bulk_discounts(prices: list[float], discount: float) -> list[float]:
    """Apply discount to multiple prices
    
    MyPy benefit: Ensures list of floats is passed, not mixed types
    """
    return [calculate_discount(price, discount) for price in prices]


def format_price(price: float, currency: str = "USD") -> str:
    """Format price with currency symbol
    
    MyPy benefit: Ensures return type is string, not accidentally returning float
    """
    symbols: dict[str, str] = {
        "USD": "$",
        "EUR": "€",
        "GBP": "£"
    }
    symbol: str = symbols.get(currency, "$")
    return f"{symbol}{price:.2f}"


# Example of a function that could have bugs without type hints
def get_user_info(user_id: int) -> User | None:
    """Get user information by ID
    
    MyPy benefit: Return type shows this can be None, preventing AttributeError
    """
    # Simulated database lookup
    users: dict[int, User] = {
        1: {
            "id": 1,
            "name": "John Doe",
            "membership_level": MembershipLevel.GOLD,
            "email": "john@example.com"
        }
    }
    return users.get(user_id)
