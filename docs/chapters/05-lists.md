# Chapter 5: Lists

Lists are ordered, mutable collections — perfect for storing test cases, test data, API responses, and any collection of items.

## What You'll Learn

- Create and access lists
- List slicing and indexing
- Modify lists (add, remove, update)
- List methods and operations
- List comprehensions

## Creating Lists

```python
# Empty list
empty = []

# List with items
test_cases = ["TC001", "TC002", "TC003"]
numbers = [1, 2, 3, 4, 5]
mixed = ["string", 42, 3.14, True]  # Can mix types

# List from range
ten_numbers = list(range(10))  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

## Accessing Elements

```python
test_cases = ["TC001", "TC002", "TC003", "TC004", "TC005"]

# Positive index (0-based)
print(test_cases[0])   # TC001
print(test_cases[1])   # TC002

# Negative index (from end)
print(test_cases[-1])  # TC005 (last item)
print(test_cases[-2])  # TC004 (second to last)

# List length
print(len(test_cases))  # 5
```

## Slicing

Get a portion of the list:

```python
data = ["a", "b", "c", "d", "e", "f", "g"]

print(data[1:4])    # ['b', 'c', 'd']  - index 1 to 3
print(data[:3])     # ['a', 'b', 'c']  - start to index 2
print(data[3:])     # ['d', 'e', 'f', 'g'] - index 3 to end
print(data[::2])    # ['a', 'c', 'e', 'g'] - every other item
print(data[::-1])   # ['g', 'f', 'e', 'd', 'c', 'b', 'a'] - reversed
```

## Modifying Lists

```python
tests = ["TC001", "TC002", "TC003"]

# Update item
tests[0] = "TC101"
print(tests)  # ['TC101', 'TC002', 'TC003']

# Add items
tests.append("TC004")        # Add to end
tests.insert(1, "TC102")     # Insert at index 1
tests.extend(["TC005", "TC006"])  # Add multiple
print(tests)  # ['TC101', 'TC102', 'TC002', 'TC003', 'TC004', 'TC005', 'TC006']

# Remove items
tests.remove("TC002")        # Remove by value
deleted = tests.pop()        # Remove and return last item
deleted_index = tests.pop(0) # Remove and return first item
# tests.clear()            # Remove all items
print(tests)  # ['TC102', 'TC003', 'TC004', 'TC005']
```

## List Methods

```python
tests = ["TC001", "TC002", "TC003", "TC002", "TC004"]

print(tests.count("TC002"))   # 2 - count occurrences
print(tests.index("TC003"))   # 2 - find index of first occurrence

tests.sort()                 # Sort in place
print(tests)  # ['TC001', 'TC002', 'TC002', 'TC003', 'TC004']

tests.reverse()              # Reverse in place
print(tests)  # ['TC004', 'TC003', 'TC002', 'TC002', 'TC001']
```

### Sorted (Returns New List)

```python
original = ["TC003", "TC001", "TC002"]
sorted_list = sorted(original)  # Returns new list, original unchanged
print(sorted_list)  # ['TC001', 'TC002', 'TC003']
print(original)     # ['TC003', 'TC001', 'TC002']

# Sort reverse
sorted_desc = sorted(original, reverse=True)
print(sorted_desc)  # ['TC003', 'TC002', 'TC001']
```

## Checking Membership

```python
tests = ["TC001", "TC002", "TC003"]

print("TC001" in tests)   # True
print("TC005" in tests)   # False

if "TC001" in tests:
    print("Test exists")
```

## Looping Through Lists

```python
tests = ["TC001", "TC002", "TC003"]

# Basic loop
for test in tests:
    print(f"Running {test}")

# With enumerate
for i, test in enumerate(tests, 1):
    print(f"{i}. {test}")
```

## List Comprehensions

Create lists concisely:

```python
# Basic comprehension
squares = [x**2 for x in range(5)]
print(squares)  # [0, 1, 4, 9, 16]

# With condition
even_numbers = [x for x in range(10) if x % 2 == 0]
print(even_numbers)  # [0, 2, 4, 6, 8]

# Transform data
test_ids = ["TC001", "TC002", "TC003"]
test_numbers = [int(tc[2:]) for tc in test_ids]
print(test_numbers)  # [1, 2, 3]
```

## Practical QA Examples

### Example 1: Test Case Management

```python
# Store test cases with details
test_cases = [
    {"id": "TC001", "name": "Login", "status": "Pass"},
    {"id": "TC002", "name": "Logout", "status": "Fail"},
    {"id": "TC003", "name": "Search", "status": "Pass"},
    {"id": "TC004", "name": "Filter", "status": "Skip"},
]

# Get all test IDs
test_ids = [tc["id"] for tc in test_cases]
print(f"Test IDs: {test_ids}")

# Get only passed tests
passed_tests = [tc for tc in test_cases if tc["status"] == "Pass"]
print(f"Passed: {[t['id'] for t in passed_tests]}")

# Count by status
statuses = [tc["status"] for tc in test_cases]
print(f"Pass: {statuses.count('Pass')}, Fail: {statuses.count('Fail')}")
```

### Example 2: Filtering API Responses

```python
# Simulate API response with multiple records
api_data = [
    {"id": 1, "name": "User1", "active": True},
    {"id": 2, "name": "User2", "active": False},
    {"id": 3, "name": "User3", "active": True},
    {"id": 4, "name": "User4", "active": True},
]

# Filter active users
active_users = [u for u in api_data if u["active"]]
print(f"Active users: {len(active_users)}")

# Get names of inactive users
inactive_names = [u["name"] for u in api_data if not u["active"]]
print(f"Inactive: {inactive_names}")

# Filter by ID range
users_above_2 = [u for u in api_data if u["id"] > 2]
print(f"ID > 2: {[u['id'] for u in users_above_2]}")
```

### Example 3: Test Data Generation

```python
# Generate test data sets
def generate_test_data_sets(count, base_id=1):
    """Generate multiple test data sets."""
    datasets = []
    for i in range(count):
        datasets.append({
            "id": base_id + i,
            "username": f"testuser{i+1}",
            "email": f"test{i+1}@example.com",
            "role": "user"
        })
    return datasets

test_data = generate_test_data_sets(5)
for data in test_data:
    print(f"ID: {data['id']}, User: {data['username']}")

# Using list comprehension (concise version)
test_data_compact = [
    {"id": i, "username": f"user{i}", "email": f"user{i}@test.com"}
    for i in range(1, 6)
]
```

### Example 4: Sorting Test Results

```python
test_results = [
    {"name": "Login Test", "time": 2.5, "status": "Pass"},
    {"name": "Search Test", "time": 1.2, "status": "Pass"},
    {"name": "Logout Test", "time": 3.8, "status": "Fail"},
    {"name": "Filter Test", "time": 0.9, "status": "Pass"},
    {"name": "Export Test", "time": 5.2, "status": "Fail"},
]

# Sort by execution time (fastest first)
by_time = sorted(test_results, key=lambda x: x["time"])
print("Fastest to slowest:")
for t in by_time:
    print(f"  {t['name']}: {t['time']}s")

# Sort by name
by_name = sorted(test_results, key=lambda x: x["name"])
print("\nAlphabetical:")
for t in by_name:
    print(f"  {t['name']}")

# Filter failed tests then sort by time
failed = [t for t in test_results if t["status"] == "Fail"]
failed_by_time = sorted(failed, key=lambda x: x["time"])
print("\nFailed tests (by time):")
for t in failed_by_time:
    print(f"  {t['name']}: {t['time']}s")
```

### Example 5: Test Metrics Calculator

```python
execution_times = [1.2, 1.5, 2.1, 0.8, 1.3, 1.1, 2.5, 0.9, 1.4, 1.0]

# Calculate various metrics
print(f"Total tests: {len(execution_times)}")
print(f"Min time: {min(execution_times)}s")
print(f"Max time: {max(execution_times)}s")
print(f"Avg time: {sum(execution_times)/len(execution_times):.2f}s")

# Find tests above threshold
slow_tests = [t for t in execution_times if t > 1.5]
print(f"Slow tests (>1.5s): {len(slow_tests)}")

# Get indexes of slow tests
slow_indexes = [i for i, t in enumerate(execution_times) if t > 1.5]
print(f"Slow test indexes: {slow_indexes}")
```

## Key Takeaways

| Method | Description | Example |
|--------|-------------|---------|
| `append()` | Add to end | `list.append(item)` |
| `insert()` | Add at position | `list.insert(0, item)` |
| `remove()` | Remove by value | `list.remove(item)` |
| `pop()` | Remove at index | `list.pop()` |
| `sort()` | Sort in place | `list.sort()` |
| `sorted()` | Return sorted copy | `sorted(list)` |
| `len()` | Get length | `len(list)` |
| `in` | Check membership | `item in list` |

## Exercises

1. Create a list of 5 test case names and print the first and last
2. Add a new test case to the list, then remove one
3. Use list comprehension to create a list of even numbers from 1-20
4. Sort a list of test execution times from longest to shortest
5. Filter a list to get only failed tests, then count them

---

*Next: Chapter 6 - Dictionaries*