# Chapter 2: Operators and Expressions

Operators let you perform calculations, comparisons, and logical operations — essential for test assertions, calculating pass rates, and building test conditions.

## What You'll Learn

- Arithmetic operators for calculations
- Comparison operators for assertions
- Logical operators for complex conditions
- Assignment operators for concise code

## Arithmetic Operators

Used for calculations — response times, pass rates, data processing:

```python
# Basic math operations
a = 10
b = 3

print(a + b)    # 13 - Addition
print(a - b)    # 7  - Subtraction
print(a * b)    # 30 - Multiplication
print(a / b)    # 3.333... - Division
print(a // b)   # 3  - Floor division (whole number)
print(a % b)    # 1  - Modulus (remainder)
print(a ** b)   # 1000 - Exponent (10^3)
```

### QA Examples

```python
# Calculate test pass rate
total_tests = 100
passed_tests = 85
failed_tests = 15

pass_rate = (passed_tests / total_tests) * 100
print(f"Pass Rate: {pass_rate}%")  # 85.0%

# Calculate average response time
response_times = [1.2, 1.5, 1.3, 1.1, 1.4]
total = sum(response_times)
average = total / len(response_times)
print(f"Average: {average}s")

# Calculate remaining tests
tests_remaining = 50 - 20
print(f"Remaining: {tests_remaining}")
```

## Comparison Operators

Used for assertions — comparing expected vs actual results:

```python
expected_status = 200
actual_status = 200

print(expected_status == actual_status)  # True - Equal
print(expected_status != actual_status)  # False - Not equal

price = 99.99
print(price > 50)      # True - Greater than
print(price < 100)     # True - Less than
print(price >= 99.99)  # True - Greater or equal
print(price <= 100)    # True - Less or equal
```

### QA Examples

```python
# Assert API response status
response_code = 201
assert response_code == 201, "Expected 201, got " + str(response_code)

# Compare response times
max_acceptable_time = 3.0
actual_time = 2.5
print(f"Within SLA: {actual_time <= max_acceptable_time}")

# Validate string content
actual_title = "Login Page"
expected_title = "Login Page"
print(f"Title matches: {actual_title == expected_title}")
```

## Logical Operators

Combine multiple conditions — useful for test logic:

```python
# and, or, not

is_logged_in = True
is_admin = False

print(is_logged_in and is_admin)  # False - both must be True
print(is_logged_in or is_admin)   # True - at least one is True
print(not is_logged_in)            # False - inverts the value
```

### Truth Tables

| A | B | A and B | A or B |
|---|---|---------|--------|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

### QA Examples

```python
# Check if test should run
is_smoke_test = True
is_critical_feature = False
should_run = is_smoke_test or is_critical_feature
print(f"Run test: {should_run}")  # True

# Validate complete login response
status_ok = True
has_token = True
has_user_data = False

is_login_successful = status_ok and has_token and has_user_data
print(f"Login complete: {is_login_successful}")  # False - missing user data

# Negative check - verify error message
error_message = "Invalid password"
is_not_blank = len(error_message) > 0
print(f"Has error: {is_not_blank}")  # True
```

## Combining Comparisons

```python
# Test if response is in success range (200-299)
status_code = 201
is_success = 200 <= status_code <= 299
print(f"Success: {is_success}")  # True

# Check if value is within bounds
response_time = 1.5
is_acceptable = 0 <= response_time <= 5.0
print(f"Acceptable: {is_acceptable}")  # True
```

## Assignment Operators

Shorthand for updating variables:

```python
test_count = 10
test_count += 5   # Same as: test_count = test_count + 5 (now 15)
test_count -= 3   # Same as: test_count = test_count - 3 (now 12)
test_count *= 2   # Same as: test_count = test_count * 2 (now 24)

print(test_count)  # 24
```

## Operator Precedence

Python follows standard math order of operations:

```python
# Parentheses → Exponents → Multiplication/Division → Addition/Subtraction
result = (10 + 5) * 2 - 8 / 4
# Step by step:
# (10 + 5) = 15
# 15 * 2 = 30
# 8 / 4 = 2
# 30 - 2 = 28
print(result)  # 28.0
```

### For QA: Use Parentheses for Clarity

```python
# Unclear - what was intended?
pass_rate = passed / total * 100

# Clear - explicitly shows order
pass_rate = (passed / total) * 100
```

## Practical QA Examples

### Example 1: Test Result Calculator

```python
# Calculate and display test metrics
total = 100
passed = 75
failed = 20
skipped = 5

pass_rate = (passed / total) * 100
fail_rate = (failed / total) * 100
skip_rate = (skipped / total) * 100

print(f"Results Summary:")
print(f"  Passed: {passed} ({pass_rate}%)")
print(f"  Failed: {failed} ({fail_rate}%)")
print(f"  Skipped: {skipped} ({skip_rate}%)")
print(f"  Total: {total}")
```

### Example 2: Multiple Assertions

```python
# Verify API response is valid
response = {
    "status": 200,
    "data": {"user": "john"},
    "time": 1.5
}

# All conditions must pass
is_valid = (
    response["status"] == 200 and
    response["data"] is not None and
    response["time"] < 3.0
)

print(f"Response valid: {is_valid}")
```

### Example 3: Test Data Validation

```python
# Validate test user data
test_user = {
    "username": "testuser",
    "email": "test@example.com",
    "age": 25,
    "is_active": True
}

# Check all fields
is_valid_username = len(test_user["username"]) >= 3
is_valid_email = "@" in test_user["email"]
is_valid_age = 18 <= test_user["age"] <= 120
is_active = test_user["is_active"] is True

all_valid = is_valid_username and is_valid_email and is_valid_age and is_active

print(f"User data valid: {all_valid}")
```

### Example 4: SLA Check

```python
# Check if API response meets SLA
sla_threshold = 2.0  # seconds

response_times = [1.2, 1.8, 2.5, 1.1, 1.9, 3.0, 1.4]
avg_time = sum(response_times) / len(response_times)

meets_sla = avg_time <= sla_threshold
print(f"Average: {avg_time:.2f}s, SLA met: {meets_sla}")

# Check worst case
max_time = max(response_times)
worst_within_sla = max_time <= sla_threshold
print(f"Max: {max_time}s, Within SLA: {worst_within_sla}")
```

## Key Takeaways

| Operator Type | Operators | Purpose |
|---------------|-----------|---------|
| Arithmetic | `+`, `-`, `*`, `/`, `//`, `%`, `**` | Math calculations |
| Comparison | `==`, `!=`, `>`, `<`, `>=`, `<=` | Compare values |
| Logical | `and`, `or`, `not` | Combine conditions |
| Assignment | `=`, `+=`, `-=`, `*=`, `/=` | Update variables |

## Exercises

1. Calculate the pass percentage given 85 passed out of 120 tests
2. Write a condition that checks if a response code is either 200 or 201
3. Create a validation that checks if a test took less than 5 seconds AND passed
4. Calculate average response time from these values: [1.1, 2.3, 1.5, 0.9, 1.8]
5. Write an assertion that checks if a string is both non-empty AND not "None"

---

*Next: Chapter 3 - Control Flow*