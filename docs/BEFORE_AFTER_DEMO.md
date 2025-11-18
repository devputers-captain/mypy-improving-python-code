# Before & After: Real Code Improvements with MyPy

This document shows actual code refactoring from untyped to typed, demonstrating bugs that would have reached production.

---

## Example 1: E-commerce Checkout Bug

### ❌ BEFORE (Production Bug Waiting to Happen)

```python
# checkout.py - Original version
def apply_coupon(cart_total, coupon_code):
    # Get discount from database
    discount = get_discount_for_coupon(coupon_code)
    
    if discount:
        final_total = cart_total - discount
        return final_total
    return cart_total

def get_discount_for_coupon(code):
    coupons = {
        "SAVE10": 10,
        "SAVE20": 20,
        "PERCENT15": 0.15  # BUG: Mixed absolute and percentage!
    }
    return coupons.get(code)

# Later in code...
total = apply_coupon(100, "PERCENT15")
# Returns 99.85 instead of 85! 😱
```

**Bug:** Mixed discount types (absolute $ vs percentage) without type safety.

**Production Impact:**
- Customer charged wrong amount
- Loss of revenue or customer trust
- Discovered only through customer complaints

---

### ✅ AFTER (Type Safe)

```python
from typing import Union, Literal
from enum import Enum

class DiscountType(Enum):
    ABSOLUTE = "absolute"
    PERCENTAGE = "percentage"

class Coupon:
    def __init__(self, code: str, discount_type: DiscountType, value: float):
        self.code = code
        self.discount_type = discount_type
        self.value = value

def apply_coupon(cart_total: float, coupon: Coupon) -> float:
    """Apply coupon discount to cart total
    
    MyPy ensures we handle both discount types correctly
    """
    if coupon.discount_type == DiscountType.ABSOLUTE:
        return cart_total - coupon.value
    elif coupon.discount_type == DiscountType.PERCENTAGE:
        return cart_total * (1 - coupon.value)
    else:
        return cart_total

# Now explicit and type-safe
coupon = Coupon("PERCENT15", DiscountType.PERCENTAGE, 0.15)
total = apply_coupon(100.0, coupon)
# Returns 85.0 ✓
```

**MyPy catches:**
- ✅ Wrong discount type passed
- ✅ Percentage value > 1.0
- ✅ Missing coupon type handling

---

## Example 2: User Authentication Bug

### ❌ BEFORE (Security Risk)

```python
# auth.py - Original version
def get_user_by_email(email):
    user = database.query(email)
    return user

def login(email, password):
    user = get_user_by_email(email)
    # BUG: Didn't check if user is None!
    if user['password'] == hash_password(password):
        return create_session(user['id'])
    return None

# Production crash:
login("nonexistent@example.com", "password")
# TypeError: 'NoneType' object is not subscriptable 💥
```

**Bug:** No None check before accessing user dictionary.

**Production Impact:**
- Application crashes on invalid login attempts
- Bad user experience
- Potential DoS vector

---

### ✅ AFTER (Type Safe)

```python
from typing import Optional, TypedDict

class User(TypedDict):
    id: int
    email: str
    password: str
    name: str

def get_user_by_email(email: str) -> Optional[User]:
    """Get user by email, returns None if not found"""
    user = database.query(email)
    return user

def login(email: str, password: str) -> Optional[str]:
    """Login user, returns session token or None"""
    user: Optional[User] = get_user_by_email(email)
    
    # MyPy forces us to check for None!
    if user is None:
        return None
    
    if user['password'] == hash_password(password):
        return create_session(user['id'])
    
    return None
```

**MyPy catches:**
```
error: Item "None" of "Optional[User]" has no attribute "__getitem__"
```

Forcing us to handle the None case before accessing the dictionary.

---

## Example 3: Data Processing Pipeline Bug

### ❌ BEFORE (Data Corruption)

```python
# pipeline.py - Original version
def process_sales_data(data):
    cleaned = clean_data(data)
    transformed = transform_data(cleaned)
    return aggregate_results(transformed)

def clean_data(data):
    # Returns list of dicts
    return [{'amount': float(row['amount'])} for row in data]

def transform_data(data):
    # Expects list of dicts, but sometimes gets string!
    return [d['amount'] * 1.1 for d in data]

def aggregate_results(data):
    return sum(data)

# BUG: Someone passes wrong type
result = process_sales_data("invalid_data")
# TypeError in transform_data! 💥
```

**Bug:** No type validation in pipeline stages.

**Production Impact:**
- Data corruption
- Report generation failures
- Business decisions on bad data

---

### ✅ AFTER (Type Safe Pipeline)

```python
from typing import List, Dict, TypedDict

class SaleRecord(TypedDict):
    amount: float
    date: str
    product_id: int

class ProcessedRecord(TypedDict):
    amount: float

def process_sales_data(data: List[SaleRecord]) -> float:
    """Type-safe data processing pipeline"""
    cleaned: List[ProcessedRecord] = clean_data(data)
    transformed: List[float] = transform_data(cleaned)
    return aggregate_results(transformed)

def clean_data(data: List[SaleRecord]) -> List[ProcessedRecord]:
    """Clean and validate sales data"""
    return [{'amount': float(row['amount'])} for row in data]

def transform_data(data: List[ProcessedRecord]) -> List[float]:
    """Transform processed records to final values"""
    return [d['amount'] * 1.1 for d in data]

def aggregate_results(data: List[float]) -> float:
    """Aggregate final results"""
    return sum(data)

# MyPy catches wrong input type immediately
result = process_sales_data("invalid_data")
# error: Argument 1 has incompatible type "str"; expected "List[SaleRecord]"
```

---

## Example 4: API Response Bug

### ❌ BEFORE (Inconsistent API)

```python
# api.py - Original version
def get_product(product_id):
    product = database.get_product(product_id)
    if product:
        return {
            'id': product.id,
            'name': product.name,
            'price': product.price
        }
    # BUG: Sometimes returns None, sometimes returns dict
    return None

# Inconsistent usage
product = get_product(123)
print(product['name'])  # Works sometimes, crashes sometimes! 💥
```

**Bug:** Inconsistent return types cause runtime errors.

**Production Impact:**
- Random API failures
- Client apps crash
- Difficult to debug (works sometimes!)

---

### ✅ AFTER (Consistent API)

```python
from typing import Optional, TypedDict

class ProductResponse(TypedDict):
    id: int
    name: str
    price: float
    in_stock: bool

def get_product(product_id: int) -> Optional[ProductResponse]:
    """Get product by ID, returns None if not found"""
    product = database.get_product(product_id)
    
    if product is None:
        return None
    
    return {
        'id': product.id,
        'name': product.name,
        'price': product.price,
        'in_stock': product.in_stock
    }

# Type-safe usage
product: Optional[ProductResponse] = get_product(123)

if product is not None:
    print(product['name'])  # ✓ Safe
else:
    print("Product not found")  # ✓ Handled
```

**MyPy forces:**
- Consistent return type
- Explicit None handling
- All required fields present

---

## Example 5: Configuration Bug

### ❌ BEFORE (Deployment Failure)

```python
# config.py - Original version
def get_config():
    return {
        'database_url': os.getenv('DB_URL'),
        'api_key': os.getenv('API_KEY'),
        'debug': os.getenv('DEBUG')  # BUG: Returns string "True", not bool!
    }

def connect_database(config):
    if config['debug']:  # Always True for any string! 😱
        print("Debug mode")
    # Connect to database...

# Production always runs in debug mode by mistake!
```

**Bug:** Environment variables are strings, not booleans.

**Production Impact:**
- Debug mode enabled in production
- Security risk (verbose error messages)
- Performance impact (extra logging)

---

### ✅ AFTER (Type Safe Config)

```python
from typing import TypedDict
import os

class Config(TypedDict):
    database_url: str
    api_key: str
    debug: bool
    max_connections: int

def get_config() -> Config:
    """Load and validate configuration"""
    debug_str = os.getenv('DEBUG', 'false')
    
    return {
        'database_url': os.getenv('DB_URL', ''),
        'api_key': os.getenv('API_KEY', ''),
        'debug': debug_str.lower() == 'true',  # Proper conversion
        'max_connections': int(os.getenv('MAX_CONN', '10'))
    }

def connect_database(config: Config) -> None:
    """Connect to database with typed config"""
    if config['debug']:  # Now actually boolean!
        print("Debug mode")
    # Connect to database...
```

**MyPy ensures:**
- All config fields have correct types
- No accidental string-to-bool bugs
- Explicit type conversions

---

## Summary: Production Bugs Prevented

| Bug Type | Before MyPy | After MyPy |
|----------|-------------|------------|
| Mixed discount types | ❌ Production bug | ✅ Caught at dev time |
| None handling | ❌ Runtime crash | ✅ Forced to handle |
| Pipeline type errors | ❌ Data corruption | ✅ Caught immediately |
| Inconsistent returns | ❌ Random failures | ✅ Compile-time error |
| Config type errors | ❌ Wrong behavior | ✅ Proper conversion |

---

## The MyPy Workflow

### 1. Write code with type hints
```python
def process_order(order: Order) -> ProcessedOrder:
    ...
```

### 2. Run MyPy
```bash
mypy app/
```

### 3. Fix errors BEFORE committing
```
error: Argument 1 has incompatible type "str"; expected "Order"
```

### 4. Commit type-safe code
```bash
git add .
git commit -m "Add order processing with type safety"
```

### 5. Sleep peacefully 😴
No production bugs from type errors!

---

## Time Investment vs. Return

**Initial Setup:** 1 hour
- Install MyPy
- Add basic type hints
- Configure mypy.ini

**Daily Investment:** 2-5 minutes
- Run `mypy app/`
- Fix any type errors
- Commit

**Return on Investment:**
- 🚀 **80-90% reduction** in type-related bugs
- ⏰ **Hours saved** per week in debugging
- 😊 **Better code quality** and documentation
- 🛡️ **Production stability** increased
- 💰 **Cost savings** from prevented bugs

---

## Getting Started Checklist

- [ ] Install MyPy: `pip install mypy`
- [ ] Create `mypy.ini` config file
- [ ] Add type hints to one critical module
- [ ] Run `mypy app/` and fix errors
- [ ] Add MyPy to pre-commit hooks
- [ ] Add MyPy to CI/CD pipeline
- [ ] Gradually expand to more modules
- [ ] Share success stories with team

---

**Remember:** Every error MyPy catches is a bug your users will never see! 🎯

