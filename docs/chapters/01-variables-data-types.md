# Chapter 1: Variables and Data Types

Understanding Python's data types is fundamental — as a QA engineer, you'll work with strings (test data), numbers (prices, quantities), and booleans (test results) constantly.

## What You'll Learn

- How to create and name variables
- Python's core data types: strings, integers, floats, booleans
- Type checking and conversion
- Working with `None`

## Variables

A variable is a container for storing data. In Python, you create a variable by assigning a value:

```python
# QA Example: Test case metadata
test_case_name = "Login with valid credentials"
test_priority = "High"
isAutomated = True
```

### Variable Naming Rules

- Start with a letter or underscore: `test_id`, `_private`
- Use descriptive names: `login_url` not `x`
- Python is case-sensitive: `TestID` and `testid` are different
- Avoid Python keywords: `if`, `class`, `def`

### Good vs Bad Naming

```python
# Good - descriptive for QA context
test_username = "admin"
login_button_text = "Sign In"
expected_status_code = 200

# Bad - cryptic
t = "admin"
b = "Sign In"
x = 200
```

## Core Data Types

### Strings (str)

Text data — test case names, error messages, URLs:

```python
# Creating strings
page_title = "Login Page"
error_message = 'Invalid credentials'
multiline_text = """This is a
multi-line string"""

# Common string operations
url = "https://example.com/login"
print(len(url))           # Length: 25
print(url.upper())        # HTTPS://EXAMPLE.COM/LOGIN
print(url.lower())        # https://example.com/login

# Check if substring exists
print("login" in url)     # True
```

### Integers (int)

Whole numbers — status codes, counts, IDs:

```python
# QA examples
status_code = 200
total_tests = 42
failed_count = 3
passed_count = total_tests - failed_count  # 39
```

### Floats (float)

Decimal numbers — response times, prices:

```python
# QA examples
response_time = 1.523  # seconds
success_rate = 87.5    # percentage
average_load_time = 2.3456
```

### Booleans (bool)

True/False values — test results, conditions:

```python
# QA examples
is_test_passed = True
is_element_visible = False
has_validation_error = True
```

## Type Checking

```python
test_data = "123"

# Check the type
print(type(test_data))        # <class 'str'>
print(type(42))               # <class 'int'>
print(type(3.14))             # <class 'float'>
print(type(True))             # <class 'bool'>

# Use isinstance() for type checking
print(isinstance(test_data, str))   # True
print(isinstance(test_data, int))   # False
```

## Type Conversion

Converting between types is common in QA work:

```python
# String to Integer
status_code = "200"
code = int(status_code)      # 200

# Integer to String
test_count = 42
message = "Running " + str(test_count) + " tests"  # "Running 42 tests"

# String to Float
response_time = "1.523"
time = float(response_time)  # 1.523

# Float to Integer (truncates decimal)
pi = 3.14159
rounded = int(pi)           # 3 (loses precision!)

# Convert to Boolean
bool("")          # False - empty string
bool("False")     # True - non-empty string
bool(0)           # False
bool(42)          # True - non-zero number
```

## Working with None

`None` represents the absence of a value — useful for optional test data:

```python
test_result = None  # Test not yet executed

# Check for None
if test_result is None:
    print("Test not run yet")

# Distinguish from empty string
empty = ""
none_value = None

print(empty == none_value)   # False - different!
print(empty is None)          # False
print(none_value is None)    # True
```

## Practical QA Examples

### Example 1: Test Case Data

```python
# Store test case information
test_case = {
    "id": "TC-001",
    "title": "Verify login with valid credentials",
    "priority": "High",
    "status": "Pass",
    "execution_time": 2.5
}

print(f"Test: {test_case['title']}")
print(f"Result: {test_case['status']}")
print(f"Time: {test_case['execution_time']}s")
```

### Example 2: API Response Validation

```python
# Simulate API response data
response_status = 200
response_body = '{"user": "admin", "token": "abc123"}'
is_successful = True

# Validate response
if response_status == 200 and is_successful:
    print("API test PASSED")
else:
    print("API test FAILED")
```

### Example 3: Test Data Conversion

```python
# Convert test data from strings to appropriate types
form_data = {
    "age": "25",
    "price": "99.99",
    "quantity": "10",
    "is_active": "true"
}

# Convert to correct types
age = int(form_data["age"])           # 25
price = float(form_data["price"])     # 99.99
quantity = int(form_data["quantity"]) # 10
is_active = form_data["is_active"].lower() == "true"  # True

print(f"Age: {age} (type: {type(age).__name__})")
print(f"Price: {price} (type: {type(price).__name__})")
print(f"Active: {is_active} (type: {type(is_active).__name__})")
```

## Key Takeaways

| Concept | Description |
|---------|-------------|
| Variables | Containers for storing data |
| Strings | Text data — use quotes `""` or `''` |
| Integers | Whole numbers without decimals |
| Floats | Numbers with decimal points |
| Booleans | True/False values |
| None | Represents "no value" |
| type() | Check the data type |
| int(), str(), float() | Convert between types |

## Exercises

1. Create variables for a test case: test name, test ID, expected result, actual result
2. Convert the string `"42"` to an integer, add 8, then convert back to string
3. Write a program that checks if a response code (stored as integer) indicates success (200-299)
4. Create variables for a login test: username, password, expected URL, actual URL, then compare them

---

*Next: Chapter 2 - Operators and Expressions*