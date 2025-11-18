# 🐍 MyPy: Improving Python Code & Catching Bugs Early

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![MyPy](https://img.shields.io/badge/mypy-checked-blue)](http://mypy-lang.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)

This repository demonstrates how **MyPy** catches bugs **before runtime**, improving code quality and preventing production crashes in a Python FastAPI project.

## 🎯 What This Project Demonstrates

### Problems MyPy Solves

1. **Wrong Argument Types** - Passing string when float is expected
2. **Missing Return Values** - Functions that forget to return in all cases
3. **None Handling** - AttributeError from not checking for None
4. **Invalid Dictionary Keys** - Typos in TypedDict fields
5. **Type Mismatches** - Wrong types in operations and assignments
6. **Wrong Number of Arguments** - Missing or extra function parameters

### Real-World Impact

**Without MyPy:**
- 🐛 Bugs found in production
- ⏰ Hours spent debugging
- 😰 Runtime crashes
- 💸 Customer complaints

**With MyPy:**
- ✅ Bugs caught in 2 seconds
- ⚡ Instant feedback
- 🛡️ Production safety
- 😊 Better code quality

## 🚀 Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/devputers-captain/mypy-improving-python-code.git
cd mypy-improving-python-code
pip install -r requirements.txt
```

### 2. Run MyPy Type Checking

**No issues**
```bash
mypy app/
```

**Expected Output:**
```
Success: no issues found in 4 source files
```

**With issues / errors**
```bash
mypy mypy_tests/
```

**Expected Output:**
```
Found [16] errors in [2] files (checked [2] source files)
```

### 3. Run the FastAPI Application

```bash
uvicorn app.main:app --reload
```

Visit: `http://localhost:8000/docs` for interactive API documentation

## 📖 Example: How MyPy Catches Bugs

### ❌ Bug Without Type Hints

```python
def calculate_discount(price, discount):
    return price * (1 - discount)

# These crash at RUNTIME:
result = calculate_discount("100", 0.1)    # TypeError
result = calculate_discount(100, "10%")    # TypeError
result = calculate_discount(100)           # TypeError
```

### ✅ Caught by MyPy

```python
def calculate_discount(price: float, discount: float) -> float:
    return price * (1 - discount)

# MyPy catches BEFORE running:
result = calculate_discount("100", 0.1)
# error: Argument 1 has incompatible type "str"; expected "float"

result = calculate_discount(100, "10%")
# error: Argument 2 has incompatible type "str"; expected "float"

result = calculate_discount(100)
# error: Missing positional argument "discount"
```

**Time saved:** Hours of debugging → 2 seconds

## ⚙️ MyPy Configuration

The project uses strict MyPy settings for maximum safety:

```ini
[mypy]
files = app
ignore_missing_imports = True
strict = True
```

### Running MyPy with Different Options

```bash
# Basic check
mypy app/

# Strict mode
mypy --strict app/

# Check specific file
mypy app/services.py

```

## 💡 Key Takeaways

1. **Type hints are documentation** - They explain what functions expect and return
2. **MyPy catches bugs early** - Before code review, before tests, before production
3. **Refactor with confidence** - Type checking ensures changes don't break code
4. **Better IDE support** - Autocomplete and inline error checking
5. **Production stability** - Fewer runtime errors mean happier customers

## 📝 License

This project is open source and available under the MIT License.

## 📬 Contact & Social

- **GitHub:** [Devputers](https://github.com/devputers-captain)
- **Medium:** Read the [Full blog post](https://medium.com/@devputers/how-mypy-saved-my-python-app-from-production-disasters-cde765bc14e3)
- **LinkedIn:** Share this [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7396527006185779200)

**Remember:** The best debugger is the one that prevents bugs from happening in the first place. 🐛➡️✅

## 📚 Additional Resources

- [MyPy Documentation](https://mypy.readthedocs.io/)
- [Type Hints Cheat Sheet](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html)
- [PEP 484 - Type Hints](https://www.python.org/dev/peps/pep-0484/)
- [FastAPI Type Hints Guide](https://fastapi.tiangolo.com/python-types/)
