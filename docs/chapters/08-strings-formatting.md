# Chapter 8: Strings and Formatting

Strings are everywhere in QA work — test data, error messages, log files, report generation. This chapter covers string manipulation and formatting.

## What You'll Learn

- String slicing and methods
- String formatting (f-strings, format)
- Split and join
- Strip and replace
- Regular expressions basics

## String Basics

```python
text = "Login test failed with error"

# Indexing
print(text[0])     # L
print(text[-1])    # r

# Slicing
print(text[0:5])   # Login
print(text[7:])     # test failed with error
print(text[:5])     # Login
```

## String Methods

```python
text = "  Test Case: Login Functionality  "

# Case conversion
print(text.upper())        #   TEST CASE: LOGIN FUNCTIONALITY
print(text.lower())        #   test case: login functionality
print(text.title())        #   Test Case: Login Functionality

# Remove whitespace
print(text.strip())        # Test Case: Login Functionality
print(text.lstrip())       # Test Case: Login Functionality  
print(text.rstrip())      #   Test Case: Login Functionality

# Find and replace
print(text.find("Login")) # 13
print(text.replace("Login", "Sign In"))  #   Test Case: Sign In Functionality
```

## Split and Join

```python
# Split - string to list
csv_line = "TC001,Login,Pass,1.5"
parts = csv_line.split(",")
print(parts)  # ['TC001', 'Login', 'Pass', '1.5']

# Split with max splits
text = "one,two,three,four,five"
print(text.split(",", 2))  # ['one', 'two', 'three,four,five']

# Join - list to string
words = ["Test", "case", "passed"]
print(" ".join(words))     # Test case passed
print("-".join(words))     # Test-case-passed

# Practical: Build CSV
headers = ["ID", "Name", "Status"]
csv = ",".join(headers)
print(csv)  # ID,Name,Status
```

## String Formatting

### F-strings (Recommended)

```python
test_name = "Login"
status = "Pass"
time_taken = 1.5

# Simple interpolation
print(f"Test: {test_name}, Status: {status}, Time: {time_taken}s")

# Format numbers
print(f"Time: {time_taken:.2f}s")  # 1.50s
print(f"Percentage: {85.5:.1f}%")  # 85.5%

# Align
print(f"{test_name:<10} | {status:<6} | {time_taken:>5}")  # Left/Right align
print(f"{test_name:^10}")  # Center align

# F-strings with expressions
passed = 80
total = 100
print(f"Pass rate: {(passed/total)*100:.1f}%")
```

### Format Method

```python
template = "Test {} result: {}"
print(template.format("TC001", "Pass"))

template = "Test {id} - {status}"
print(template.format(id="TC001", status="Pass"))
```

## Practical QA Examples

### Example 1: Test Report Formatting

```python
def format_test_report(test_results):
    """Format test results as a readable table."""
    header = f"{'Test ID':<10} {'Name':<15} {'Status':<10} {'Time':<8}"
    separator = "-" * len(header)

    lines = [header, separator]

    for result in test_results:
        line = f"{result['id']:<10} {result['name']:<15} {result['status']:<10} {result['time']:<8}"
        lines.append(line)

    return "\n".join(lines)

results = [
    {"id": "TC001", "name": "Login", "status": "Pass", "time": "1.2s"},
    {"id": "TC002", "name": "Logout", "status": "Fail", "time": "0.8s"},
    {"id": "TC003", "name": "Search", "status": "Pass", "time": "1.5s"},
]

print(format_test_report(results))
```

### Example 2: Parse CSV Test Data

```python
csv_data = """TC001,admin,password123,200,Success
TC002,invalid,wrongpass,401,Invalid credentials
TC003,user@test.com,test123,200,Login successful"""

lines = csv_data.strip().split("\n")

print(f"{'ID':<8} {'Username':<20} {'Status':<8} {'Message'}")
print("-" * 60)

for line in lines:
    parts = line.split(",")
    test_id, username, password, status, message = parts

    # Format output
    status_color = "✓" if status == "200" else "✗"
    print(f"{test_id:<8} {username:<20} {status_color} {status:<6} {message}")
```

### Example 3: Build Test Data Strings

```python
def build_test_user_data(username, email, role="user"):
    """Build formatted test data string."""
    return f"User: {username} | Email: {email} | Role: {role}"

# Generate multiple users
users = []
for i in range(1, 4):
    user = build_test_user_data(
        username=f"testuser{i}",
        email=f"test{i}@example.com",
        role="admin" if i == 1 else "user"
    )
    users.append(user)

for u in users:
    print(u)
```

### Example 4: Log Message Formatting

```python
def log_test_event(event_type, test_id, message):
    """Format log messages consistently."""
    import datetime
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"[{timestamp}] [{event_type}] {test_id}: {message}"

print(log_test_event("INFO", "TC001", "Test started"))
print(log_test_event("PASS", "TC001", "All assertions passed"))
print(log_test_event("FAIL", "TC002", "Expected 200, got 404"))
print(log_test_event("ERROR", "TC003", "Connection timeout"))
```

### Example 5: Clean and Normalize Test Data

```python
def normalize_test_input(user_input):
    """Clean and normalize user input."""
    # Remove leading/trailing whitespace
    cleaned = user_input.strip()

    # Convert to lowercase for comparison
    normalized = cleaned.lower()

    # Replace multiple spaces with single space
    normalized = " ".join(normalized.split())

    return normalized

test_inputs = [
    "  TestUser123 ",
    "  testuser123 ",
    "  TESTUSER123  ",
    "   Test  User  123   "
]

for input_val in test_inputs:
    normalized = normalize_test_input(input_val)
    print(f"'{input_val}' -> '{normalized}'")
```

## Key String Methods

| Method | Description |
|--------|-------------|
| `strip()` | Remove leading/trailing whitespace |
| `upper()` / `lower()` | Change case |
| `split(sep)` | Split string into list |
| `join(list)` | Join list into string |
| `replace(old, new)` | Replace substring |
| `find(sub)` | Find index of substring |
| `startswith(prefix)` | Check prefix |
| `endswith(suffix)` | Check suffix |

## Exercises

1. Parse a comma-separated string of test IDs and print each
2. Format test results into a table with aligned columns
3. Create an f-string that shows pass rate with 1 decimal place
4. Clean up a list of test names that have extra whitespace
5. Build a log message with timestamp and test details

---

*Next: Chapter 9 - File I/O*