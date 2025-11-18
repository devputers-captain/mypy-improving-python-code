from app.models import MembershipLevel, User


def get_user_discount() -> float:
    """Simulate a dependency that calculates a discount
    
    MyPy benefit: Return type is explicitly float, not int or None
    """
    # Example logic, could be replaced with database fetch
    return 0.1  # 10% discount


def get_current_user() -> User:
    """Simulate getting current user from authentication
    
    MyPy benefit: Guarantees User type is returned with all required fields
    """
    # In real app, this would validate JWT token and fetch from DB
    return {
        "id": 1,
        "name": "Jane Smith",
        "membership_level": MembershipLevel.SILVER,
        "email": "jane@example.com"
    }
