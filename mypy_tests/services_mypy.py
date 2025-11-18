"""
This file contains INTENTIONAL BUGS to demonstrate what MyPy catches!

Run: mypy app/services_without_mypy.py

You should see multiple type errors that would cause runtime crashes.
This shows the value of MyPy in catching bugs early!
"""

from app.models import MembershipLevel, Product, User


# BUG 1: Wrong return type - says str but returns float
def calculate_discount(price: float, discount: float) -> str:
    """Apply discount and return final price
    
    BUG: Return type says 'str' but we return float!
    MyPy will catch: Incompatible return value type
    """
    if discount < 0 or discount > 1:
        raise ValueError("Discount must be between 0 and 1")
    return price * (1 - discount)  # Returns float, not str!


# BUG 2: Missing return statement for some code paths
def get_membership_discount(membership: MembershipLevel) -> float:
    """Get discount rate based on membership level
    
    BUG: Forgot to return for PLATINUM level!
    MyPy will catch: Missing return statement
    """
    if membership == MembershipLevel.BRONZE:
        return 0.05
    elif membership == MembershipLevel.SILVER:
        return 0.10
    elif membership == MembershipLevel.GOLD:
        return 0.15
    # OOPS! Forgot PLATINUM - returns None implicitly!


# BUG 3: Wrong types passed to function
def calculate_user_discount(user: User, product: Product) -> float:
    """Calculate final price for a user based on their membership
    
    BUG: Passing string instead of float to calculate_discount!
    MyPy will catch: Argument type incompatible
    """
    base_price = str(product["price"])  # Convert to string (wrong!)
    discount: float = get_membership_discount(user["membership_level"])
    return calculate_discount(base_price, discount)  # Passing string as first arg!


# BUG 4: Returns wrong type
def process_bulk_discounts(prices: list[float], discount: float) -> list[float]:
    """Apply discount to multiple prices
    
    BUG: Returns list of strings instead of floats!
    MyPy will catch: Incompatible return type
    """
    # BUG: Converting to strings instead of keeping as floats
    return [str(calculate_discount(price, discount)) for price in prices]


# BUG 5: Wrong return type - returns float instead of string
def format_price(price: float, currency: str = "USD") -> str:
    """Format price with currency symbol
    
    BUG: Returns float instead of string!
    MyPy will catch: Incompatible return value type
    """
    return price  # Should return formatted string, not float!


# BUG 6: Accessing Optional without None check
def get_user_email(user_id: int) -> str:
    """Get user email by ID
    
    BUG: get_user_info returns Optional[User] but we don't check for None!
    MyPy will catch: Item "None" has no attribute
    """
    user = get_user_info(user_id)
    # BUG: What if user is None? This will crash!
    return user["email"]  # Accessing without None check!


# BUG 7: Wrong dictionary key (typo)
def get_user_name(user: User) -> str:
    """Get user name
    
    BUG: Typo in dictionary key!
    MyPy will catch: Invalid key for TypedDict
    """
    return user["nmae"]  # Typo! Should be "name"


# BUG 8: Wrong type in list
def calculate_totals() -> list[float]:
    """Calculate some totals
    
    BUG: List contains mixed types (float and string)
    MyPy will catch: List item has incompatible type
    """
    prices: list[float] = [10.5, 20.0, "30.5"]  # String in float list!
    return prices


# BUG 9: Missing required parameter
def test_discount_calculation() -> None:
    """Test function with missing parameter
    
    BUG: Missing required parameter 'discount'
    MyPy will catch: Missing positional argument
    """
    result = calculate_discount(100.0)  # Missing discount parameter!
    print(result)


# BUG 10: Wrong Enum value
def test_membership() -> float:
    """Test membership discount
    
    BUG: Passing string instead of Enum
    MyPy will catch: Argument has incompatible type
    """
    return get_membership_discount("gold")  # Should be MembershipLevel.GOLD


# Helper function to demonstrate the bugs
def get_user_info(user_id: int) -> User | None:
    """Get user information by ID"""
    users: dict[int, User] = {
        1: {
            "id": 1,
            "name": "John Doe",
            "membership_level": MembershipLevel.GOLD,
            "email": "john@example.com"
        }
    }
    return users.get(user_id)


# BUG 11: Calling function with wrong types
def demonstrate_bugs() -> None:
    """Demonstrate various type errors
    
    Multiple bugs in this function!
    """
    # BUG: Passing string instead of float
    price1 = calculate_discount("100", 0.1)
    
    # BUG: Passing int instead of float for discount
    price2 = calculate_discount(100.0, 10)  # 10 instead of 0.1
    
    # BUG: Result from calculate_discount is str (wrong type) but treating as float
    total = price1 + price2  # Can't add strings!
    
    # BUG: Passing wrong type to format_price
    formatted = format_price("99.99")  # Passing string instead of float
    
    print(total, formatted)
