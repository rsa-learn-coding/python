# Chapter 6: Dictionaries

Dictionaries store key-value pairs — ideal for test configurations, test data, JSON responses, and any structured data with named fields.

## What You'll Learn

- Create and access dictionaries
- Add, update, delete entries
- Iterate over dictionaries
- Dictionary methods
- Nested dictionaries

## Creating Dictionaries

```python
# Empty dictionary
config = {}

# With initial data
test_config = {
    "base_url": "https://api.example.com",
    "timeout": 30,
    "retry_count": 3,
    "headless": True
}

print(test_config)
```

## Accessing Values

```python
user = {
    "username": "testuser",
    "email": "test@example.com",
    "role": "admin",
    "is_active": True
}

# Access by key
print(user["username"])           # testuser
print(user.get("email"))          # test@example.com

# Get with default (avoids error if key missing)
print(user.get("phone", "N/A"))   # N/A
print(user.get("phone"))          # None
```

## Modifying Dictionaries

```python
test_data = {"id": 1, "name": "Test"}

# Update values
test_data["name"] = "Updated Name"
test_data["status"] = "Pass"  # Add new key

# Update multiple
test_data.update({"status": "Fail", "priority": "High"})
print(test_data)

# Delete
del test_data["priority"]    # Delete key
removed = test_data.pop("status")  # Remove and return
print(test_data)
```

## Iterating Over Dictionaries

```python
config = {
    "base_url": "https://api.example.com",
    "timeout": 30,
    "retry_count": 3,
    "headless": True
}

# Iterate over keys
for key in config:
    print(key)

# Iterate over values
for value in config.values():
    print(value)

# Iterate over key-value pairs
for key, value in config.items():
    print(f"{key}: {value}")
```

## Dictionary Methods

```python
data = {"a": 1, "b": 2, "c": 3}

print(list(data.keys()))   # ['a', 'b', 'c'] - all keys
print(list(data.values())) # [1, 2, 3] - all values
print(list(data.items()))  # [('a', 1), ('b', 2), ('c', 3)]

# Check if key exists
print("a" in data)   # True
print("z" in data)   # False
```

## Dictionary Comprehensions

```python
# Create dictionary from comprehension
squares = {x: x**2 for x in range(5)}
print(squares)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# With condition
even_squares = {x: x**2 for x in range(10) if x % 2 == 0}
print(even_squares)  # {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}
```

## Nested Dictionaries

```python
# Test suite with multiple test configurations
test_suite = {
    "login_tests": {
        "base_url": "https://app.example.com/login",
        "test_data": ["user1", "admin", "guest"],
        "expected_status": 200
    },
    "api_tests": {
        "base_url": "https://api.example.com",
        "auth_token": "Bearer token123",
        "timeout": 30
    }
}

# Access nested values
print(test_suite["login_tests"]["base_url"])
print(test_suite["api_tests"]["timeout"])
```

## Practical QA Examples

### Example 1: Test Configuration

```python
# Store test environment configuration
test_config = {
    "env": "staging",
    "base_url": "https://staging.example.com",
    "browser": "chrome",
    "headless": True,
    "timeout": 30,
    "max_retries": 3,
    "credentials": {
        "username": "testuser",
        "password": "testpass"
    }
}

# Access config values
print(f"Environment: {test_config['env']}")
print(f"Browser: {test_config['browser']}")
print(f"Username: {test_config['credentials']['username']}")

# Update config for different environment
test_config.update({
    "env": "production",
    "base_url": "https://app.example.com"
})
print(f"Updated URL: {test_config['base_url']}")
```

### Example 2: Test Results Storage

```python
# Store test results keyed by test ID
test_results = {
    "TC001": {"name": "Login", "status": "Pass", "time": 1.2},
    "TC002": {"name": "Logout", "status": "Pass", "time": 0.8},
    "TC003": {"name": "Search", "status": "Fail", "time": 2.1},
    "TC004": {"name": "Filter", "status": "Pass", "time": 0.5},
}

# Get specific result
print(f"TC003: {test_results['TC003']}")

# Update a result
test_results["TC003"]["status"] = "Pass"
test_results["TC003"]["time"] = 1.9

# Get all failed tests
failed = {k: v for k, v in test_results.items() if v["status"] == "Fail"}
print(f"Failed: {failed}")

# Count pass/fail
statuses = [v["status"] for v in test_results.values()]
print(f"Pass: {statuses.count('Pass')}, Fail: {statuses.count('Fail')}")
```

### Example 3: API Response as Dictionary

```python
# Simulate JSON API response
api_response = {
    "status": "success",
    "code": 200,
    "data": {
        "users": [
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob", "email": "bob@example.com"},
            {"id": 3, "name": "Charlie", "email": "charlie@example.com"}
        ],
        "total": 3,
        "page": 1
    },
    "timestamp": "2024-01-15T10:30:00Z"
}

# Navigate the nested structure
print(f"Status: {api_response['status']}")
print(f"Total users: {api_response['data']['total']}")

# Get all user emails
emails = [user["email"] for user in api_response["data"]["users"]]
print(f"Emails: {emails}")

# Check for specific data
if api_response["data"]["users"]:
    first_user = api_response["data"]["users"][0]
    print(f"First user: {first_user['name']}")
```

### Example 4: Test Data Builder

```python
def create_test_user(**kwargs):
    """Create a test user dictionary with defaults."""
    user = {
        "username": kwargs.get("username", "testuser"),
        "email": kwargs.get("email", "test@example.com"),
        "age": kwargs.get("age", 25),
        "role": kwargs.get("role", "user"),
        "is_active": kwargs.get("is_active", True)
    }
    return user

# Create multiple users with different overrides
user1 = create_test_user(username="john", role="admin")
user2 = create_test_user(email="jane@test.com", age=30)
user3 = create_test_user(username="bob", is_active=False)

print(user1)
print(user2)
print(user3)

# Store in dictionary by ID
users_db = {
    1: user1,
    2: user2,
    3: user3
}

# Lookup user by ID
print(users_db[2]["email"])
```

### Example 5: Environment-Based Config Switching

```python
# Define configs for different environments
configs = {
    "dev": {
        "base_url": "http://localhost:3000",
        "api_url": "http://localhost:8080/api",
        "debug": True
    },
    "staging": {
        "base_url": "https://staging.example.com",
        "api_url": "https://api-staging.example.com",
        "debug": True
    },
    "production": {
        "base_url": "https://example.com",
        "api_url": "https://api.example.com",
        "debug": False
    }
}

def get_config(env):
    """Get configuration for specified environment."""
    if env in configs:
        return configs[env]
    raise ValueError(f"Unknown environment: {env}")

# Use config
current_env = "staging"
config = get_config(current_env)
print(f"Using {current_env} environment")
print(f"Base URL: {config['base_url']}")
print(f"API URL: {config['api_url']}")
```

## Key Takeaways

| Method/Operation | Description |
|-----------------|-------------|
| `dict[key]` | Access value by key |
| `dict.get(key, default)` | Safe access with default |
| `dict[key] = value` | Add/update entry |
| `del dict[key]` | Delete entry |
| `dict.pop(key)` | Remove and return |
| `dict.keys()` | Get all keys |
| `dict.values()` | Get all values |
| `dict.items()` | Get key-value pairs |
| `key in dict` | Check if key exists |
| `{k: v for k, v in dict.items()}` | Dict comprehension |

## Exercises

1. Create a dictionary with test environment settings (URL, browser, timeout)
2. Access a nested value from a dictionary (e.g., credentials inside config)
3. Use dict comprehension to create a dictionary mapping test IDs to their names
4. Update an existing dictionary with new key-value pairs
5. Write a function that accepts **kwargs and returns a test data dictionary

---

*Next: Chapter 7 - Sets and Tuples*