# Chapter 7: Sets and Tuples

Sets and tuples are specialized data structures with unique properties — sets for unique collections and tuples for immutable sequences.

## What You'll Learn

- Create and use sets
- Set operations (union, intersection, difference)
- Create and use tuples
- Unpacking
- When to use each type

## Sets

Sets are unordered collections of unique elements:

```python
# Create a set
test_ids = {"TC001", "TC002", "TC003", "TC001"}  # Duplicate removed!
print(test_ids)  # {'TC001', 'TC002', 'TC003'}

# Empty set (note: not {})
empty_set = set()

# Set from list
unique_tags = set(["bug", "ui", "api", "bug", "performance"])
print(unique_tags)  # {'bug', 'ui', 'api', 'performance'}
```

## Set Operations

```python
set_a = {"TC001", "TC002", "TC003", "TC004"}
set_b = {"TC003", "TC004", "TC005", "TC006"}

# Union - all elements from both sets
print(set_a | set_b)                    # {'TC001', 'TC002', 'TC003', 'TC004', 'TC005', 'TC006'}
print(set_a.union(set_b))               # Same as above

# Intersection - elements in both sets
print(set_a & set_b)                     # {'TC003', 'TC004'}
print(set_a.intersection(set_b))         # Same as above

# Difference - elements in set_a but not in set_b
print(set_a - set_b)                     # {'TC001', 'TC002'}
print(set_a.difference(set_b))           # Same as above

# Symmetric difference - elements in either but not both
print(set_a ^ set_b)                     # {'TC001', 'TC002', 'TC005', 'TC006'}
print(set_a.symmetric_difference(set_b)) # Same as above
```

## Set Methods

```python
tests = {"TC001", "TC002", "TC003"}

# Add elements
tests.add("TC004")
tests.update(["TC005", "TC006"])
print(tests)  # {'TC001', 'TC002', 'TC003', 'TC004', 'TC005', 'TC006'}

# Remove elements
tests.remove("TC001")       # Raises error if not found
tests.discard("TC999")       # No error if not found
removed = tests.pop()        # Remove and return random element

# Check subset/superset
set1 = {"TC001", "TC002"}
set2 = {"TC001", "TC002", "TC003", "TC004"}

print(set1.issubset(set2))   # True - set1 is subset of set2
print(set2.issuperset(set1)) # True - set2 contains set1
```

## When to Use Sets

```python
# Find unique values from a list
test_runs = ["TC001", "TC002", "TC001", "TC003", "TC002", "TC001"]
unique_runs = set(test_runs)
print(unique_runs)  # {'TC001', 'TC002', 'TC003'}

# Find duplicate test IDs
test_list = ["TC001", "TC002", "TC001", "TC003", "TC004", "TC002"]
seen = set()
duplicates = set()

for test_id in test_list:
    if test_id in seen:
        duplicates.add(test_id)
    else:
        seen.add(test_id)

print(f"Duplicates found: {duplicates}")  # {'TC001', 'TC002'}
```

## Tuples

Tuples are ordered, immutable sequences:

```python
# Create a tuple
coordinates = (10, 20)
rgb_color = (255, 128, 0)

# Single element tuple (note the comma!)
single = ("value",)  # This is a tuple
not_tuple = ("value")  # This is just a string

# Tuple with multiple types
test_case = ("TC001", "Login Test", "Pass", 1.5)
print(test_case[0])  # TC001
print(test_case[-1]) # 1.5
```

## Tuple Unpacking

```python
# Unpack tuple into variables
point = (10, 20)
x, y = point
print(f"x: {x}, y: {y}")  # x: 10, y: 20

# Partial unporing with *
user = ("john", "john@email.com", "user")
username, email, *roles = user
print(f"User: {username}, Email: {email}")  # User: john, Email: john@email.com

# * captures remaining as list
first, *middle, last = (1, 2, 3, 4, 5)
print(f"First: {first}, Middle: {middle}, Last: {last}")
# First: 1, Middle: [2, 3, 4], Last: 5
```

## Tuple Methods

```python
test_data = ("TC001", "TC002", "TC003", "TC002", "TC001")

print(test_data.count("TC001"))  # 2 - count occurrences
print(test_data.index("TC003")) # 2 - index of first occurrence

# Check membership
print("TC001" in test_data)  # True
```

## Named Tuples (Advanced)

```python
from collections import namedtuple

# Define a named tuple
TestCase = namedtuple("TestCase", ["id", "name", "status", "time"])

# Create instances
tc1 = TestCase("TC001", "Login", "Pass", 1.5)
tc2 = TestCase("TC002", "Logout", "Fail", 0.8)

# Access by index or name
print(tc1[0])   # TC001
print(tc1.name) # Login

# Convert to dictionary
print(tc1._asdict())
# {'id': 'TC001', 'name': 'Login', 'status': 'Pass', 'time': 1.5}
```

## Practical QA Examples

### Example 1: Find Unique Test Tags

```python
# List of test tags (with duplicates)
test_tags = [
    "smoke", "regression", "api", "smoke", "ui",
    "regression", "api", "smoke", "database"
]

unique_tags = set(test_tags)
print(f"Unique tags: {unique_tags}")
print(f"Count: {len(unique_tags)}")
```

### Example 2: Compare Two Test Suites

```python
# Two test suites
suite_a = {"TC001", "TC002", "TC003", "TC004", "TC005"}
suite_b = {"TC003", "TC004", "TC005", "TC006", "TC007"}

# Find common tests
common = suite_a & suite_b
print(f"Common tests: {common}")

# Find tests only in suite_a
only_a = suite_a - suite_b
print(f"Only in A: {only_a}")

# Find tests only in suite_b
only_b = suite_b - suite_a
print(f"Only in B: {only_b}")

# All unique tests
all_tests = suite_a | suite_b
print(f"All unique tests: {all_tests}")
```

### Example 3: Test Result as Tuple

```python
# Store test results as tuple
def create_result(test_id, test_name, status, time_taken):
    return (test_id, test_name, status, time_taken)

results = [
    create_result("TC001", "Login", "Pass", 1.2),
    create_result("TC002", "Logout", "Pass", 0.8),
    create_result("TC003", "Search", "Fail", 2.1),
    create_result("TC004", "Filter", "Pass", 0.5),
]

# Access and display
print(f"{'Test ID':<10} {'Name':<10} {'Status':<10} {'Time':<6}")
print("-" * 40)
for result in results:
    test_id, name, status, time_taken = result
    print(f"{test_id:<10} {name:<10} {status:<10} {time_taken:<6}")
```

### Example 4: Using Named Tuple for Test Data

```python
from collections import namedtuple

TestResult = namedtuple("TestResult", ["id", "name", "status", "message", "timestamp"])

# Simulate test results
results = [
    TestResult("TC001", "Login", "PASS", "All assertions passed", "2024-01-15 10:00:00"),
    TestResult("TC002", "Logout", "FAIL", "Expected 'Success', got 'Error'", "2024-01-15 10:01:00"),
    TestResult("TC003", "Search", "PASS", "Response time within SLA", "2024-01-15 10:02:00"),
]

# Process results
passed = [r for r in results if r.status == "PASS"]
failed = [r for r in results if r.status == "FAIL"]

print(f"Passed: {len(passed)}, Failed: {len(failed)}")

# Show failed details
print("\nFailed Tests:")
for r in failed:
    print(f"  {r.id}: {r.name}")
    print(f"    Message: {r.message}")
```

### Example 5: Set Operations for Test Coverage

```python
# Define test coverage
api_tests = {"test_login", "test_logout", "test_get_user", "test_create_user", "test_delete_user"}
ui_tests = {"test_login_page", "test_logout_page", "test_home_page", "test_profile_page"}
integration_tests = {"test_login_flow", "test_checkout_flow", "test_registration"}

# Find which API tests are not covered by integration
api_not_integration = api_tests - integration_tests
print(f"API tests needing integration: {api_not_integration}")

# Find overlap between UI and API
ui_and_api = ui_tests & api_tests
print(f"UI-API overlap: {ui_and_api}")

# Total test coverage
all_tests = api_tests | ui_tests | integration_tests
print(f"Total unique tests: {len(all_tests)}")
```

## Key Takeaways

| Feature | Sets | Tuples |
|---------|------|--------|
| Ordered | No | Yes |
| Mutable | Yes (add/remove) | No |
| Duplicates | No | Yes |
| Syntax | `{a, b, c}` | `(a, b, c)` |
| Use case | Unique collections | Fixed sequences |

| Set Operations | Method | Operator |
|---------------|--------|----------|
| Union | `set.union(other)` | `set \| other` |
| Intersection | `set.intersection(other)` | `set & other` |
| Difference | `set.difference(other)` | `set - other` |
| Symmetric diff | `set.symmetric_difference(other)` | `set ^ other` |

## Exercises

1. Create a set from a list that has duplicate test IDs and find unique ones
2. Find the intersection between two test suites
3. Create a tuple representing test result (id, name, status) and unpack it
4. Use namedtuple to create a structured test case object
5. Find tests that are in one suite but not the other

---

*Next: Chapter 8 - Strings and Formatting*