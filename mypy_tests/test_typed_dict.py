from typing import TypedDict


class User(TypedDict):
    id: int
    name: str
    email: str
    membership_level: str

def process_payment(user: User) -> float:
    # MyPy knows exactly what fields exist
    discount = 0.05
    
    # Typo? MyPy catches it!
    email = user["emial"]  # error: Invalid key "emial"
    
    return 100 * discount