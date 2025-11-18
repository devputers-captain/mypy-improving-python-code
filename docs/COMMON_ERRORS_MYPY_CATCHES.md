# Common Errors MyPy Catches (With Examples)

This document lists real-world bugs that MyPy catches during development, saving you from runtime crashes.

---

## 1. Wrong Argument Type

### Error Code: `arg-type`

```python
# ❌ Bug
def calculate_total(price: float) -> float:
    return price * 1.1

calculate_total("99.99")  # Passing string instead of float
```

**MyPy Error:**
```
error: Argument 1 to "calculate_total" has incompatible type "str"; expected "float"
```

**Runtime Without MyPy:**
```
TypeError: can't multiply sequence by non-int of type 'float'
```

---

## 2. Missing Return Statement

### Error Code: `return`

```python
# ❌ Bug
def get_discount(level: str) -> float:
    if level == "gold":
        return 0.15
    elif level == "silver":
        return 0.10
    # Missing return for other cases!
```

**MyPy Error:**
```
error: Missing return statement
```

**Runtime Without MyPy:**
```
TypeError: unsupported operand type(s) for *: 'int' and 'NoneType'
```

---

## 3. None Not Handled

### Error Code: `union-attr`

```python
# ❌ Bug
def get_user(user_id: int) -> User | None:
    return users.get(user_id)

user = get_user(999)
print(user["name"])  # Could be None!
```

**MyPy Error:**
```
error: Item "None" of "User | None" has no attribute "__getitem__"
```

**Runtime Without MyPy:**
```
TypeError: 'NoneType' object is not subscriptable
```

**✅ Fix:**
```python
user = get_user(999)
if user is not None:
    print(user["name"])
```

---

## 4. Wrong Return Type

### Error Code: `return-value`

```python
# ❌ Bug
def format_price(price: float) -> str:
    return price  # Forgot to format as string!
```

**MyPy Error:**
```
error: Incompatible return value type (got "float", expected "str")
```

**Runtime Without MyPy:**
```
TypeError: can only concatenate str (not "float") to str
```

---

## 5. Invalid Dictionary Key

### Error Code: `typeddict-item`

```python
# ❌ Bug
from typing import TypedDict

class User(TypedDict):
    id: int
    name: str
    email: str

def get_email(user: User) -> str:
    return user["emial"]  # Typo!
```

**MyPy Error:**
```
error: TypedDict "User" has no key "emial"
```

**Runtime Without MyPy:**
```
KeyError: 'emial'
```

---

## 6. Missing Required Key

### Error Code: `typeddict-item`

```python
# ❌ Bug
class Product(TypedDict):
    id: int
    name: str
    price: float

product: Product = {
    "id": 1,
    "name": "Widget"
    # Missing 'price'!
}
```

**MyPy Error:**
```
error: Missing key "price" for TypedDict "Product"
```

**Runtime Without MyPy:**
```
KeyError: 'price'  # Later when accessed
```

---

## 7. Too Many/Few Arguments

### Error Code: `call-arg`

```python
# ❌ Bug
def calculate_discount(price: float, discount: float) -> float:
    return price * (1 - discount)

result = calculate_discount(100.0)  # Missing discount argument
```

**MyPy Error:**
```
error: Missing positional argument "discount" in call to "calculate_discount"
```

**Runtime Without MyPy:**
```
TypeError: calculate_discount() missing 1 required positional argument: 'discount'
```

---

## 8. Wrong Collection Type

### Error Code: `arg-type`

```python
# ❌ Bug
def sum_prices(prices: list[float]) -> float:
    return sum(prices)

prices = [10.5, "20", 30.5]  # Mixed types!
total = sum_prices(prices)
```

**MyPy Error:**
```
error: List item 1 has incompatible type "str"; expected "float"
```

**Runtime Without MyPy:**
```
TypeError: unsupported operand type(s) for +: 'float' and 'str'
```

---

## 9. Incompatible Types in Operations

### Error Code: `operator`

```python
# ❌ Bug
def calculate(a: int, b: str) -> int:
    return a + b  # Can't add int and str
```

**MyPy Error:**
```
error: Unsupported operand types for + ("int" and "str")
```

**Runtime Without MyPy:**
```
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

---

## 10. Wrong Enum Value

### Error Code: `arg-type`

```python
# ❌ Bug
from enum import Enum

class Status(Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"

def set_status(status: Status) -> None:
    print(f"Status: {status}")

set_status("active")  # String, not Enum!
```

**MyPy Error:**
```
error: Argument 1 to "set_status" has incompatible type "str"; expected "Status"
```

**Runtime Without MyPy:**
```
# No immediate error, but incorrect behavior
```

**✅ Fix:**
```python
set_status(Status.ACTIVE)
```

---

## 11. Attribute Not Found

### Error Code: `attr-defined`

```python
# ❌ Bug
class User:
    def __init__(self, name: str):
        self.name = name

user = User("John")
print(user.email)  # Attribute doesn't exist!
```

**MyPy Error:**
```
error: "User" has no attribute "email"
```

**Runtime Without MyPy:**
```
AttributeError: 'User' object has no attribute 'email'
```

---

## 12. Unreachable Code

### Error Code: `unreachable`

```python
# ❌ Bug
def get_price(item_id: int) -> float:
    return 99.99
    print("This never runs")  # Unreachable!
```

**MyPy Error:**
```
error: Statement is unreachable
```

**Runtime Without MyPy:**
```
# Code after return silently ignored
```

---

## 13. Redundant Cast

### Error Code: `redundant-cast`

```python
# ❌ Unnecessary
from typing import cast

def get_price() -> float:
    return cast(float, 99.99)  # Already a float!
```

**MyPy Error:**
```
error: Redundant cast to "float"
```

---

## 14. Unused Type Ignore Comment

### Error Code: `unused-ignore`

```python
# ❌ Unnecessary
def calculate(x: float) -> float:
    return x * 2  # type: ignore  # No error to ignore!
```

**MyPy Error:**
```
error: Unused "type: ignore" comment
```

---

## 15. Incompatible Override

### Error Code: `override`

```python
# ❌ Bug
class Base:
    def process(self, value: int) -> int:
        return value

class Derived(Base):
    def process(self, value: str) -> str:  # Changed signature!
        return value
```

**MyPy Error:**
```
error: Argument 1 of "process" is incompatible with supertype "Base"
```

**Runtime Without MyPy:**
```
# Breaks Liskov Substitution Principle
# Causes subtle bugs when using Base type
```

---

## Summary Table

| Error Type | MyPy Catches | Runtime Impact |
|-----------|--------------|----------------|
| Wrong type | ✅ Yes | TypeError |
| Missing return | ✅ Yes | TypeError/None errors |
| None not handled | ✅ Yes | TypeError |
| Invalid dict key | ✅ Yes | KeyError |
| Missing arguments | ✅ Yes | TypeError |
| Wrong collection type | ✅ Yes | TypeError |
| Wrong enum value | ✅ Yes | Logic bugs |
| Missing attribute | ✅ Yes | AttributeError |
| Unreachable code | ✅ Yes | Silent bug |

---

## Running MyPy to Find These

```bash
# Check all files
mypy app/

# Show error codes
mypy --show-error-codes app/

# Strict mode (catches more)
mypy --strict app/

# Specific file
mypy app/services.py
```

---

## Configuration for Maximum Safety

```ini
# mypy.ini
[mypy]
files = app
python_version = 3.11

# Strict options
disallow_untyped_defs = True
disallow_any_unimported = True
no_implicit_optional = True
warn_return_any = True
warn_unused_ignores = True
warn_redundant_casts = True
warn_unreachable = True
strict_equality = True
check_untyped_defs = True
```

---

## Pro Tips

1. **Start with basic checks**: Don't enable `--strict` immediately
2. **Fix errors incrementally**: One module at a time
3. **Use `reveal_type()`**: Debug MyPy's inferred types
4. **Read error messages carefully**: They're usually very clear
5. **Use `# type: ignore` sparingly**: Only when absolutely necessary

---

**Bottom Line:** Every error MyPy catches is a production bug prevented. 🛡️

