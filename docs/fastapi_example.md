# FastAPI with MyPy: Complete Example

This document shows how MyPy improves FastAPI applications.

## Benefits of MyPy with FastAPI

1. **Request/Response Type Safety**: Ensure correct data structures
2. **Dependency Injection**: Type-safe dependencies
3. **Model Validation**: Catch schema errors early
4. **Refactoring Confidence**: Change APIs safely

---

## Example: E-commerce Discount API

### Models (app/models.py)

```python
from typing import TypedDict, Optional
from enum import Enum

class MembershipLevel(str, Enum):
    BRONZE = "bronze"
    SILVER = "silver"
    GOLD = "gold"
    PLATINUM = "platinum"

class User(TypedDict):
    id: int
    name: str
    membership_level: MembershipLevel
    email: Optional[str]

class Product(TypedDict):
    id: int
    name: str
    price: float
    category: str
```

### Services (app/services.py)

```python
def calculate_discount(price: float, discount: float) -> float:
    """MyPy ensures float inputs and output"""
    if discount < 0 or discount > 1:
        raise ValueError("Discount must be between 0 and 1")
    return price * (1 - discount)

def get_membership_discount(membership: MembershipLevel) -> float:
    """MyPy ensures only valid MembershipLevel enum values"""
    discount_map: Dict[MembershipLevel, float] = {
        MembershipLevel.BRONZE: 0.05,
        MembershipLevel.SILVER: 0.10,
        MembershipLevel.GOLD: 0.15,
        MembershipLevel.PLATINUM: 0.20,
    }
    return discount_map[membership]
```

### API Routes (app/main.py)

```python
@app.get("/discounted-price/")
def discounted_price(
    price: float,
    discount: float = Depends(get_user_discount)
) -> Dict[str, Any]:
    """MyPy checks parameter types"""
    final_price: float = calculate_discount(price, discount)
    return {
        "original_price": price,
        "discounted_price": final_price
    }
```

---

## Common FastAPI + MyPy Patterns

### 1. Typed Dependencies

```python
# dependencies.py
def get_current_user() -> User:
    """Return type guarantees User structure"""
    return {
        "id": 1,
        "name": "Jane",
        "membership_level": MembershipLevel.GOLD,
        "email": "jane@example.com"
    }

# main.py
@app.get("/profile/")
def profile(user: User = Depends(get_current_user)) -> Dict[str, str]:
    # MyPy knows 'user' has all User fields
    return {"name": user["name"], "level": user["membership_level"].value}
```

### 2. Optional Query Parameters

```python
from typing import Optional

@app.get("/search/")
def search(
    query: str,
    limit: Optional[int] = None,
    offset: int = 0
) -> Dict[str, Any]:
    # MyPy forces us to handle None case for limit
    max_results: int = limit if limit is not None else 100
    return {"results": [], "limit": max_results}
```

### 3. List Type Safety

```python
@app.post("/bulk-discount/")
def bulk_discount(
    prices: List[float],
    discount: float
) -> Dict[str, Any]:
    # MyPy ensures prices is List[float], not mixed types
    discounted: List[float] = [
        calculate_discount(p, discount) for p in prices
    ]
    return {"discounted_prices": discounted}
```

### 4. Error Handling with Type Guards

```python
from typing import Optional

def get_user_info(user_id: int) -> Optional[User]:
    """Returns None if user not found"""
    return users.get(user_id)

@app.get("/user/{user_id}")
def get_user(user_id: int) -> Dict[str, Any]:
    user: Optional[User] = get_user_info(user_id)
    
    # MyPy forces us to check for None
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Now MyPy knows user is not None
    return {"name": user["name"]}
```

---

## Testing with MyPy

### Test Files Also Benefit

```python
# tests/test_services.py
from app.services import calculate_discount

def test_calculate_discount() -> None:
    """MyPy checks test code too"""
    result: float = calculate_discount(100.0, 0.1)
    assert result == 90.0
    
    # MyPy catches test bugs:
    # calculate_discount("100", 0.1)  # error: Expected float
```

---

## Configuration (mypy.ini)

```ini
[mypy]
files = app
python_version = 3.11
warn_return_any = True
warn_unused_configs = True
disallow_untyped_defs = True
disallow_any_unimported = False
no_implicit_optional = True
warn_redundant_casts = True
warn_unused_ignores = True
warn_no_return = True
check_untyped_defs = True
strict_equality = True
```

---

## CI/CD Integration

```yaml
# .github/workflows/ci.yml
- name: Run MyPy
  run: |
    pip install mypy
    mypy app/
    
- name: Run Tests
  run: pytest tests/
```

---

## Development Workflow

```bash
# 1. Write code with type hints
vim app/services.py

# 2. Check types
mypy app/

# 3. Fix any errors MyPy found
# (much faster than waiting for runtime errors!)

# 4. Run tests
pytest tests/

# 5. Start server
uvicorn app.main:app --reload
```

---

## Real-World Impact

### Before MyPy
- 🐛 Bug found in production: User got AttributeError
- ⏰ Time to fix: 2 hours (find, debug, test, deploy)
- 😓 Customer impact: Downtime and frustration

### After MyPy
- ✅ Bug caught during development: MyPy error message
- ⏰ Time to fix: 2 minutes (fix, re-run mypy)
- 😊 Customer impact: None - never deployed

---

## Tips for Success

1. **Start with loose config**: Don't use `--strict` initially
2. **Add types gradually**: Start with public APIs
3. **Use `# type: ignore` sparingly**: Only when necessary
4. **Run MyPy in CI**: Prevent untyped code from merging
5. **Enable in IDE**: Get real-time feedback while coding

## MyPy's Scope: Type Checking, Not Code Quality

### MyPy focuses on:
    - ✅ Type correctness
    - ✅ Type mismatches
    - ✅ Missing type hints (in strict mode)
    - ✅ Incompatible types

### MyPy does NOT check:
    - ❌ Unused imports
    - ❌ Unused variables
    - ❌ Code style issues
    - ❌ Dead code