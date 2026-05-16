# Chapter 3: Control Flow

Control flow lets your code make decisions and repeat actions — essential for test logic, handling different test scenarios, and processing test data.

## What You'll Learn

- `if`, `elif`, `else` for decisions
- `for` loops for iterating
- `while` loops for conditions
- `break`, `continue`, and `range()`

## Conditional Statements (if/elif/else)

Execute code based on conditions:

```python
test_result = "Pass"

if test_result == "Pass":
    print("Test passed!")
elif test_result == "Fail":
    print("Test failed!")
elif test_result == "Skipped":
    print("Test was skipped")
else:
    print("Unknown result")
```

### QA Example: Status Code Handling

```python
def handle_response(status_code):
    if status_code == 200:
        return "Success"
    elif status_code == 201:
        return "Created"
    elif status_code == 400:
        return "Bad Request"
    elif status_code == 401:
        return "Unauthorized"
    elif status_code == 404:
        return "Not Found"
    elif status_code == 500:
        return "Server Error"
    else:
        return f"Unknown status: {status_code}"

print(handle_response(200))   # Success
print(handle_response(404))   # Not Found
print(handle_response(999))    # Unknown status: 999
```

### Nested Conditions

```python
response = {
    "status": 200,
    "data": {"user": "admin"}
}

if response["status"] == 200:
    if response["data"]:
        print("Valid response with data")
    else:
        print("Valid response but no data")
else:
    print(f"Error: {response['status']}")
```

## For Loops

Iterate over sequences — test data, test cases, API responses:

```python
test_cases = ["TC001", "TC002", "TC003", "TC004", "TC005"]

for test in test_cases:
    print(f"Running {test}")
```

### Looping Through Data

```python
# Iterate over a list
test_results = [200, 201, 404, 500, 200]

for code in test_results:
    if code >= 200 and code < 300:
        print(f"{code}: Success")
    elif code >= 400:
        print(f"{code}: Error")
```

### Using range()

Generate sequences of numbers:

```python
# range(stop) - 0 to stop-1
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# range(start, stop) - start to stop-1
for i in range(10, 15):
    print(i)  # 10, 11, 12, 13, 14

# range(start, stop, step)
for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8

# Useful for running N test iterations
for i in range(3):
    print(f"Iteration {i + 1}")
```

### QA Examples with For Loops

```python
# Run multiple test cases
test_data = [
    {"username": "admin", "expected": "Login Success"},
    {"username": "invalid", "expected": "Login Failed"},
    {"username": "locked", "expected": "Account Locked"}
]

for i, test in enumerate(test_data, 1):
    print(f"Test {i}: {test['username']} → {test['expected']}")
```

## While Loops

Repeat until a condition is met:

```python
# Basic while loop
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    print(f"Attempt {attempts + 1}")
    attempts += 1

print("Max attempts reached")
```

### QA Example: Retry Logic

```python
def wait_for_element(max_wait=10):
    wait_time = 0
    while wait_time < max_wait:
        print(f"Waiting... {wait_time}s")
        # In real code: check if element appears
        # if element_found: break
        wait_time += 1

    if wait_time >= max_wait:
        print("Timeout - element not found")
    else:
        print("Element found!")

wait_for_element()
```

## Loop Control

### break — Exit the loop

```python
# Stop when you find a failure
test_results = ["Pass", "Pass", "Fail", "Pass", "Fail"]

for i, result in enumerate(test_results, 1):
    if result == "Fail":
        print(f"Stopping at test {i} - Failed!")
        break
    print(f"Test {i}: {result}")
```

### continue — Skip iteration

```python
# Skip failed tests
test_results = ["Pass", "Fail", "Pass", "Fail", "Pass"]

for i, result in enumerate(test_results, 1):
    if result == "Fail":
        print(f"Test {i}: Skipped (was Failed)")
        continue
    print(f"Test {i}: {result}")
```

### enumerate() — Get index and value

```python
# Track position while iterating
tests = ["Login", "Logout", "Search", "Filter"]

for index, test in enumerate(tests):
    print(f"Test #{index + 1}: {test}")
```

## Practical QA Examples

### Example 1: Test Execution Reporter

```python
test_results = [
    {"id": "TC001", "name": "Login", "status": "Pass"},
    {"id": "TC002", "name": "Logout", "status": "Pass"},
    {"id": "TC003", "name": "Search", "status": "Fail"},
    {"id": "TC004", "name": "Filter", "status": "Pass"},
    {"id": "TC005", "name": "Export", "status": "Skip"},
]

print("=" * 50)
print("TEST EXECUTION REPORT")
print("=" * 50)

passed = 0
failed = 0
skipped = 0

for test in test_results:
    status = test["status"]
    print(f"{test['id']}: {test['name']} - {status}")

    if status == "Pass":
        passed += 1
    elif status == "Fail":
        failed += 1
    elif status == "Skip":
        skipped += 1

print("=" * 50)
print(f"Total: {len(test_results)}")
print(f"Passed: {passed}, Failed: {failed}, Skipped: {skipped}")
print("=" * 50)
```

### Example 2: Data Validation with Conditions

```python
user_data = {
    "username": "testuser",
    "email": "test@example.com",
    "age": 17,
    "role": "user"
}

# Validate before test
errors = []

# Check username
if len(user_data["username"]) < 3:
    errors.append("Username too short")

# Check email
if "@" not in user_data["email"]:
    errors.append("Invalid email format")

# Check age (must be 18+)
if user_data["age"] < 18:
    errors.append("User must be 18 or older")

# Check role
valid_roles = ["user", "admin", "moderator"]
if user_data["role"] not in valid_roles:
    errors.append(f"Invalid role: {user_data['role']}")

if errors:
    print("Validation FAILED:")
    for error in errors:
        print(f"  - {error}")
else:
    print("All validations PASSED")
```

### Example 3: API Response Handling

```python
api_responses = [
    {"code": 200, "body": {"success": True}},
    {"code": 201, "body": {"created": True}},
    {"code": 400, "body": {"error": "Invalid input"}},
    {"code": 401, "body": {"error": "Unauthorized"}},
    {"code": 500, "body": {"error": "Server error"}},
]

for response in api_responses:
    code = response["code"]

    if code == 200 or code == 201:
        print(f"✓ Status {code}: Success - proceed with test")
    elif code == 400:
        print(f"✗ Status {code}: Bad Request - check test data")
    elif code == 401:
        print(f"✗ Status {code}: Unauthorized - check credentials")
    elif code == 403:
        print(f"✗ Status {code}: Forbidden - check permissions")
    elif code == 404:
        print(f"✗ Status {code}: Not Found - check endpoint")
    elif code >= 500:
        print(f"✗ Status {code}: Server Error - infrastructure issue")
    else:
        print(f"? Status {code}: Unknown response")
```

### Example 4: Test Data Generation

```python
# Generate test users
user_count = 5

print("Generating test users:")
for i in range(1, user_count + 1):
    user = {
        "id": i,
        "username": f"testuser{i}",
        "email": f"testuser{i}@test.com",
        "role": "user" if i % 3 != 0 else "admin"
    }
    print(f"  {user['username']} ({user['role']})")
```

## Key Takeaways

| Concept | Syntax | Use Case |
|---------|--------|----------|
| if/elif/else | `if condition:` | Make decisions |
| for loop | `for item in sequence:` | Iterate over data |
| while loop | `while condition:` | Repeat until true |
| break | `break` | Exit loop early |
| continue | `continue` | Skip iteration |
| enumerate() | `for i, item in enumerate()` | Get index + value |
| range() | `range(start, stop, step)` | Generate numbers |

## Exercises

1. Write a program that prints "Pass" for scores >= 70, "Fail" for scores < 70
2. Loop through a list of test names and print each with a number
3. Create a while loop that stops after 5 attempts
4. Use break to stop looping when you find "Fail" in test results
5. Write a validation that checks each item in a list of emails has "@" symbol

---

*Next: Chapter 4 - Functions*