# Chapter 9: File I/O

Reading and writing files is essential for test automation — loading test data, saving test results, reading configuration files, and working with CSV/JSON.

## What You'll Learn

- Read and write text files
- Work with JSON files
- Work with CSV files
- Context managers (with statement)
- File paths

## Reading Files

```python
# Basic file reading
file = open("test_data.txt", "r")
content = file.read()
print(content)
file.close()

# Read line by line
file = open("test_data.txt", "r")
for line in file:
    print(line.strip())
file.close()

# Read all lines as list
file = open("test_data.txt", "r")
lines = file.readlines()
file.close()
```

## Using Context Manager (Recommended)

```python
# Automatically closes file - safer
with open("test_data.txt", "r") as file:
    content = file.read()
    print(content)
# File automatically closed after this block
```

## Writing Files

```python
# Write (overwrites existing)
with open("output.txt", "w") as file:
    file.write("Test line 1\n")
    file.write("Test line 2\n")

# Append (add to existing)
with open("output.txt", "a") as file:
    file.write("Appended line\n")
```

## Reading CSV Files

```python
import csv

# Read CSV
with open("test_data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)  # List of columns

# Read CSV with headers
with open("test_data.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["test_id"], row["status"])
```

## Writing CSV Files

```python
import csv

# Write CSV
test_results = [
    ["TC001", "Login", "Pass", "1.2"],
    ["TC002", "Logout", "Fail", "0.8"],
    ["TC003", "Search", "Pass", "1.5"]
]

with open("results.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Test", "Status", "Time"])  # Header
    writer.writerows(test_results)

# Write CSV with DictWriter
test_data = [
    {"id": "TC001", "status": "Pass"},
    {"id": "TC002", "status": "Fail"}
]

with open("results_dict.csv", "w", newline="") as file:
    fieldnames = ["id", "status"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(test_data)
```

## Working with JSON

```python
import json

# Read JSON
with open("config.json", "r") as file:
    config = json.load(file)
    print(config["base_url"])

# Write JSON
config = {
    "base_url": "https://api.example.com",
    "timeout": 30,
    "tests": ["TC001", "TC002", "TC003"]
}

with open("config.json", "w") as file:
    json.dump(config, file, indent=2)

# Parse JSON string
json_string = '{"status": "success", "data": [1, 2, 3]}'
data = json.loads(json_string)
print(data["status"])
```

## Practical QA Examples

### Example 1: Load Test Data from JSON

```python
import json
import os

# test_data.json
# {
#     "users": [
#         {"username": "admin", "password": "admin123", "role": "admin"},
#         {"username": "user1", "password": "pass123", "role": "user"}
#     ],
#     "api_endpoints": {
#         "login": "/api/auth/login",
#         "users": "/api/users"
#     }
# }

def load_test_data(filepath="test_data.json"):
    """Load test data from JSON file."""
    if not os.path.exists(filepath):
        return None

    with open(filepath, "r") as f:
        return json.load(f)

# Usage
data = load_test_data()
if data:
    users = data.get("users", [])
    for user in users:
        print(f"User: {user['username']}, Role: {user['role']}")
```

### Example 2: Save Test Results to CSV

```python
import csv
from datetime import datetime

def save_test_results(results, filename="test_results.csv"):
    """Save test results to CSV file."""
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Test ID", "Test Name", "Status", "Duration (s)", "Error"])

        for result in results:
            writer.writerow([
                result.get("timestamp", datetime.now().isoformat()),
                result["test_id"],
                result["test_name"],
                result["status"],
                result.get("duration", ""),
                result.get("error", "")
            ])

# Example usage
results = [
    {"test_id": "TC001", "test_name": "Login", "status": "PASS", "duration": 1.2},
    {"test_id": "TC002", "test_name": "Logout", "status": "FAIL", "duration": 0.8, "error": "Timeout"},
    {"test_id": "TC003", "test_name": "Search", "status": "PASS", "duration": 1.5}
]

save_test_results(results)
print("Results saved to test_results.csv")
```

### Example 3: Read Configuration from File

```python
# config.txt format:
# base_url=https://example.com
# timeout=30
# browser=chrome

def load_config(filename="config.txt"):
    """Load configuration from key=value file."""
    config = {}
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if line and "=" in line:
                key, value = line.split("=", 1)
                config[key.strip()] = value.strip()
    return config

config = load_config()
print(f"URL: {config.get('base_url')}")
print(f"Timeout: {config.get('timeout')}")
```

### Example 4: Create Test Data File

```python
import json
import os

def create_sample_test_data():
    """Create sample test data JSON file."""
    test_data = {
        "test_suite": "Smoke Tests",
        "environment": "staging",
        "test_cases": [
            {
                "id": "TC001",
                "name": "Login with valid credentials",
                "endpoint": "/api/login",
                "method": "POST",
                "payload": {
                    "username": "admin",
                    "password": "admin123"
                },
                "expected_status": 200
            },
            {
                "id": "TC002",
                "name": "Login with invalid credentials",
                "endpoint": "/api/login",
                "method": "POST",
                "payload": {
                    "username": "admin",
                    "password": "wrong"
                },
                "expected_status": 401
            }
        ]
    }

    with open("sample_test_data.json", "w") as f:
        json.dump(test_data, f, indent=2)

    print("Test data file created!")

create_sample_test_data()
```

### Example 5: Append Test Logs

```python
def append_test_log(test_id, status, message):
    """Append a test execution log entry."""
    from datetime import datetime
    timestamp = datetime.now().isoformat()
    log_entry = f"{timestamp} | {test_id} | {status} | {message}\n"

    with open("test_execution.log", "a") as f:
        f.write(log_entry)

# Simulate test execution
append_test_log("TC001", "PASS", "All assertions passed")
append_test_log("TC002", "FAIL", "Expected 200 but got 404")
append_test_log("TC003", "PASS", "Response time within SLA")

print("Logs appended to test_execution.log")
```

## Working with File Paths

```python
import os

# Get current directory
print(os.getcwd())

# Check if file exists
print(os.path.exists("test.txt"))

# Join paths
path = os.path.join("data", "test_data", "config.json")
print(path)

# Get file name and directory
print(os.path.basename("data/test/config.json"))  # config.json
print(os.path.dirname("data/test/config.json"))   # data/test

# List files in directory
for file in os.listdir("."):
    print(file)
```

## Key Takeaways

| Operation | Method |
|-----------|--------|
| Read text | `file.read()` or `file.readline()` |
| Write text | `file.write(string)` |
| Read CSV | `csv.reader()` or `csv.DictReader()` |
| Write CSV | `csv.writer()` or `csv.DictWriter()` |
| Read JSON | `json.load(file)` |
| Write JSON | `json.dump(data, file)` |
| Safe access | Use `with` statement |

## Exercises

1. Create a JSON file with test configuration and read it back
2. Write test results to a CSV file with proper headers
3. Read a text file and count the number of lines
4. Append multiple log entries to a file
5. Read a CSV file and filter rows with "Fail" status

---

*Next: Chapter 10 - Exception Handling*