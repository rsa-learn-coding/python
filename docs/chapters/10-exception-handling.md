# Chapter 10: Exception Handling

Exception handling lets your test scripts handle errors gracefully — important for robust automation that doesn't crash when things go wrong.

## What You'll Learn

- Try/except blocks
- Multiple exceptions
- Finally block
- Raising exceptions
- Common exceptions

## Basic Try/Except

```python
# Handle potential errors
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
```

## Handling Multiple Exceptions

```python
try:
    value = int("not a number")
    result = 10 / value
except ValueError:
    print("Invalid number format")
except ZeroDivisionError:
    print("Cannot divide by zero")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## The Else and Finally

```python
try:
    file = open("test.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("File not found")
else:
    print("File read successfully")  # Only runs if no exception
finally:
    print("Cleanup code runs always")
    # file.close() would go here
```

## Raising Exceptions

```python
def validate_test_data(data):
    """Validate test data and raise exceptions if invalid."""
    if "username" not in data:
        raise ValueError("Username is required")

    if len(data["username"]) < 3:
        raise ValueError("Username must be at least 3 characters")

    return True

# Usage
try:
    validate_test_data({"username": "ab"})
except ValueError as e:
    print(f"Validation failed: {e}")
```

## Common Exceptions

| Exception | When it occurs |
|-----------|---------------|
| `ZeroDivisionError` | Division by zero |
| `ValueError` | Invalid value type |
| `TypeError` | Wrong type operation |
| `KeyError` | Dictionary key not found |
| `IndexError` | List index out of range |
| `FileNotFoundError` | File doesn't exist |
| `AssertionError` | Assert statement fails |

## Practical QA Examples

### Example 1: Safe API Response Handling

```python
def get_nested_value(data, keys, default=None):
    """Safely get nested dictionary value."""
    try:
        value = data
        for key in keys:
            value = value[key]
        return value
    except (KeyError, TypeError, IndexError):
        return default

# Test with sample data
response = {
    "status": "success",
    "data": {
        "user": {
            "name": "John",
            "email": "john@example.com"
        }
    }
}

# Safe access
print(get_nested_value(response, ["data", "user", "name"]))  # John
print(get_nested_value(response, ["data", "user", "phone"], "N/A"))  # N/A
print(get_nested_value(response, ["error", "message"]))  # None
```

### Example 2: Test Data Loader with Fallback

```python
import json

def load_test_data(filename="test_data.json"):
    """Load test data with fallback to defaults."""
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Warning: {filename} not found, using defaults")
        return {"default": "value"}
    except json.JSONDecodeError as e:
        print(f"Invalid JSON in {filename}: {e}")
        return {}

# Usage
data = load_test_data("missing_file.json")  # Falls back to defaults
data = load_test_data("test_data.json")    # Loads actual file
```

### Example 3: HTTP Status Check

```python
def check_response(response):
    """Check HTTP response and raise on error."""
    status = response.get("status_code", 0)

    if status == 400:
        raise ValueError("Bad Request - check your parameters")
    elif status == 401:
        raise ValueError("Unauthorized - check your credentials")
    elif status == 404:
        raise ValueError("Not Found - resource doesn't exist")
    elif status >= 500:
        raise RuntimeError(f"Server Error - status code {status}")

    return True

# Test
responses = [
    {"status_code": 200},
    {"status_code": 404},
    {"status_code": 500}
]

for resp in responses:
    try:
        check_response(resp)
        print(f"Response {resp['status_code']}: OK")
    except (ValueError, RuntimeError) as e:
        print(f"Response {resp['status_code']}: {e}")
```

### Example 4: Robust Test Assertion

```python
def assert_equals(actual, expected, message=""):
    """Assert with detailed error message."""
    try:
        assert actual == expected
        return True
    except AssertionError:
        error_msg = f"Assertion failed: expected '{expected}', got '{actual}'"
        if message:
            error_msg = f"{message} - {error_msg}"
        raise AssertionError(error_msg)

# Test
try:
    assert_equals(200, 200, "Status code check")
    print("Test passed!")
except AssertionError as e:
    print(f"Test failed: {e}")

try:
    assert_equals(404, 200, "Status code check")
except AssertionError as e:
    print(f"Test failed: {e}")
```

### Example 5: Retry with Exception Handling

```python
import time

def retry_operation(func, max_retries=3, delay=1):
    """Retry a function on failure."""
    last_error = None

    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            last_error = e
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt < max_retries - 1:
                time.sleep(delay)

    raise RuntimeError(f"Failed after {max_retries} attempts: {last_error}")

# Simulate a flaky operation
def fetch_data():
    import random
    if random.random() < 0.7:
        raise ConnectionError("Connection failed")
    return {"data": "success"}

try:
    result = retry_operation(fetch_data, max_retries=3)
    print(f"Success: {result}")
except RuntimeError as e:
    print(f"Final failure: {e}")
```

## Best Practices

1. **Be specific** — Catch specific exceptions, not just `Exception`
2. **Log errors** — Print or log what went wrong
3. **Clean up** — Use `finally` for cleanup code
4. **Don't suppress** — Don't silently catch exceptions without handling

```python
# Bad - catches everything
try:
    do_something()
except:
    pass

# Good - handles specific error
try:
    do_something()
except FileNotFoundError as e:
    print(f"File missing: {e}")
    raise  # Re-raise if needed
```

## Exercises

1. Write a function that safely divides two numbers, handling division by zero
2. Create a function that reads a file but handles FileNotFoundError gracefully
3. Write a validation function that raises ValueError for invalid test data
4. Use try/except/finally to handle file operations safely
5. Create a retry mechanism that tries 3 times before giving up

---

*Next: Chapter 11 - Modules and Packages*