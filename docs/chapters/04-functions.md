# Chapter 4: Functions

Functions let you write reusable code blocks — essential for creating test helper functions, page objects, and reusable validation logic.

## What You'll Learn

- Define and call functions
- Parameters and arguments
- Return values
- Default parameters
- *args and **kwargs

## Defining a Function

```python
def greet():
    print("Hello, World!")

greet()  # Call the function
```

### Function with Parameters

```python
def greet_user(name):
    print(f"Hello, {name}!")

greet_user("John")    # Hello, John!
greet_user("Jane")    # Hello, Jane!
```

## Return Values

Functions can return data back to the caller:

```python
def calculate_pass_rate(passed, total):
    if total == 0:
        return 0
    rate = (passed / total) * 100
    return rate

result = calculate_pass_rate(85, 100)
print(f"Pass rate: {result}%")  # Pass rate: 85.0%
```

### Multiple Return Values

```python
def get_test_stats(passed, failed, skipped):
    total = passed + failed + skipped
    pass_rate = (passed / total) * 100 if total > 0 else 0
    return total, pass_rate

total, rate = get_test_stats(80, 15, 5)
print(f"Total: {total}, Pass Rate: {rate}%")
```

## Default Parameters

Provide default values for parameters:

```python
def create_test_user(username, role="user", is_active=True):
    return {
        "username": username,
        "role": role,
        "active": is_active
    }

# Use defaults
user1 = create_test_user("test1")
print(user1)  # {'username': 'test1', 'role': 'user', 'active': True}

# Override defaults
user2 = create_test_user("test2", "admin", False)
print(user2)  # {'username': 'test2', 'role': 'admin', 'active': False}
```

## *args and **kwargs

### *args — Variable positional arguments

```python
def sum_all(*args):
    total = 0
    for num in args:
        total += num
    return total

print(sum_all(1, 2, 3))        # 6
print(sum_all(10, 20, 30, 40)) # 100
```

### **kwargs — Variable keyword arguments

```python
def create_test_case(**kwargs):
    # kwargs is a dictionary
    test_case = {
        "id": kwargs.get("id", "TC-001"),
        "title": kwargs.get("title", "Untitled"),
        "priority": kwargs.get("priority", "Medium"),
        "status": kwargs.get("status", "Not Run")
    }
    return test_case

tc1 = create_test_case(id="TC-101", title="Login Test")
print(tc1)  # {'id': 'TC-101', 'title': 'Login Test', 'priority': 'Medium', 'status': 'Not Run'}
```

## Documenting Functions (Docstrings)

```python
def validate_email(email):
    """
    Validate an email address format.

    Args:
        email (str): The email address to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if "@" in email and "." in email:
        return True
    return False

print(validate_email("test@example.com"))  # True
print(validate_email("invalid"))           # False
```

## Practical QA Examples

### Example 1: API Test Helper

```python
def assert_response(response, expected_status):
    """
    Assert that API response has expected status code.

    Args:
        response: Response object with .status_code attribute
        expected_status: Expected status code (int)
    """
    actual = response.status_code
    if actual == expected_status:
        print(f"✓ Status {actual} matches expected {expected_status}")
        return True
    else:
        print(f"✗ Status {actual} != expected {expected_status}")
        return False

# Usage (simulated)
class MockResponse:
    def __init__(self, status_code):
        self.status_code = status_code

assert_response(MockResponse(200), 200)  # ✓
assert_response(MockResponse(404), 200)  # ✗
```

### Example 2: Test Data Generator

```python
def generate_test_users(count, prefix="user"):
    """
    Generate a list of test user dictionaries.

    Args:
        count (int): Number of users to generate
        prefix (str): Prefix for username

    Returns:
        list: List of user dictionaries
    """
    users = []
    for i in range(1, count + 1):
        users.append({
            "id": i,
            "username": f"{prefix}{i}",
            "email": f"{prefix}{i}@test.com",
            "password": "Test123!"
        })
    return users

users = generate_test_users(3, "qa")
for user in users:
    print(f"{user['username']} - {user['email']}")
```

### Example 3: Validation Functions

```python
def validate_test_data(data):
    """
    Validate test data has required fields.

    Args:
        data (dict): Test data to validate

    Returns:
        tuple: (is_valid, error_messages)
    """
    errors = []

    required_fields = ["username", "email", "age"]
    for field in required_fields:
        if field not in data:
            errors.append(f"Missing required field: {field}")

    if "email" in data and "@" not in data["email"]:
        errors.append("Invalid email format")

    if "age" in data:
        if not isinstance(data["age"], int):
            errors.append("Age must be an integer")
        elif data["age"] < 18:
            errors.append("Age must be 18 or older")

    return len(errors) == 0, errors

# Test validation
valid_data = {"username": "test", "email": "test@test.com", "age": 25}
is_valid, errors = validate_test_data(valid_data)
print(f"Valid: {is_valid}, Errors: {errors}")

invalid_data = {"username": "test", "email": "invalid"}
is_valid, errors = validate_test_data(invalid_data)
print(f"Valid: {is_valid}, Errors: {errors}")
```

### Example 4: Test Report Generator

```python
def generate_report(test_results, suite_name="Test Suite"):
    """
    Generate a test report summary.

    Args:
        test_results (list): List of test result dictionaries
        suite_name (str): Name of the test suite

    Returns:
        dict: Report summary
    """
    passed = sum(1 for r in test_results if r["status"] == "Pass")
    failed = sum(1 for r in test_results if r["status"] == "Fail")
    skipped = sum(1 for r in test_results if r["status"] == "Skip")
    total = len(test_results)

    return {
        "suite": suite_name,
        "total": total,
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
        "pass_rate": (passed / total * 100) if total > 0 else 0
    }

results = [
    {"name": "Login", "status": "Pass"},
    {"name": "Logout", "status": "Pass"},
    {"name": "Search", "status": "Fail"},
    {"name": "Filter", "status": "Pass"},
]

report = generate_report(results, "Smoke Tests")
print(f"Suite: {report['suite']}")
print(f"Total: {report['total']}, Passed: {report['passed']}")
print(f"Pass Rate: {report['pass_rate']:.1f}%")
```

### Example 5: Reusable Assertion Helper

```python
def assert_equals(actual, expected, field_name=""):
    """
    Assert two values are equal, print result.

    Args:
        actual: Actual value
        expected: Expected value
        field_name: Name of field being tested (for logging)
    """
    prefix = f"{field_name}: " if field_name else ""

    if actual == expected:
        print(f"✓ {prefix}Expected '{expected}', got '{actual}'")
        return True
    else:
        print(f"✗ {prefix}Expected '{expected}', got '{actual}'")
        return False

assert_equals(200, 200, "Status Code")
assert_equals("admin", "admin", "Username")
assert_equals(42, 43, "Count")
```

## Lambda Functions

Anonymous functions — useful for simple operations:

```python
# Lambda for sorting
test_scores = [("TC001", 85), ("TC002", 92), ("TC003", 78)]
sorted_tests = sorted(test_scores, key=lambda x: x[1], reverse=True)
print(sorted_tests)  # [('TC002', 92), ('TC001', 85), ('TC003', 78)]

# Lambda for filtering
passed_tests = list(filter(lambda x: x[1] >= 80, test_scores))
print(passed_tests)  # [('TC001', 85), ('TC002', 92)]
```

## Key Takeaways

| Concept | Syntax | Use Case |
|---------|--------|----------|
| Function definition | `def function_name():` | Create reusable code |
| Parameters | `def func(arg):` | Input values |
| Return | `return value` | Output values |
| Default args | `def func(arg=default):` | Optional parameters |
| *args | `def func(*args):` | Variable positional args |
| **kwargs | `def func(**kwargs):` | Variable keyword args |
| Docstring | `"""Description"""` | Document function |
| Lambda | `lambda x: x + 1` | Anonymous function |

## Exercises

1. Write a function that takes a status code and returns "Success" or "Error"
2. Create a function with default parameters for test priority and status
3. Write a function that accepts multiple test scores and returns the average
4. Create a validation function that checks if a username is valid (3+ chars, alphanumeric)
5. Write a function that takes a list of test results and returns a summary dictionary

---

*Next: Chapter 5 - Data Structures: Lists*