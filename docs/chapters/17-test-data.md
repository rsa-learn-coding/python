# Chapter 17: Test Data Management

Test data management is crucial for effective automation. Learn to generate, store, and manage test data.

## What You'll Learn

- Generate test data
- Load test data from files
- Use Faker for realistic data
- Data-driven testing

## Generating Test Data

```python
import random
import string

# Random strings
random_string = ''.join(random.choices(string.ascii_letters, k=10))
print(random_string)  # e.g., "kJhGfMnPqR"

# Random numbers
random_number = random.randint(1, 100)
print(random_number)

# Random from list
test_status = random.choice(["Pass", "Fail", "Skip"])
print(test_status)

# Random email
def generate_email():
    username = ''.join(random.choices(string.ascii_lowercase, k=8))
    domain = random.choice(["gmail.com", "yahoo.com", "test.com"])
    return f"{username}@domain}"

print(generate_email())
```

## Using Faker Library

```bash
pip install faker
```

```python
from faker import Faker

fake = Faker()

# Generate fake data
print(fake.name())           # John Smith
print(fake.email())          # john@example.com
print(fake.address())        # 123 Main St, City, State
print(fake.phone_number())  # (555) 123-4567
print(fake.url())            # https://www.example.com
print(fake.text())           # Lorem ipsum...

# Generate multiple
for _ in range(3):
    print(fake.email())

# Custom locale
fake = Faker(['en_US', 'en_GB'])
print(fake.name())  # Mix of US and UK names
```

## Loading Test Data from Files

```python
import json
import csv

# Load from JSON
def load_json_data(filename):
    with open(filename, 'r') as f:
        return json.load(f)

# Load from CSV
def load_csv_data(filename):
    data = []
    with open(filename, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append(row)
    return data

# Load test cases
test_cases = load_json_data("test_cases.json")
for tc in test_cases:
    print(tc["name"])
```

## Data-Driven Testing

```python
import pytest
import json

# Test data file: test_data.json
# [
#   {"username": "admin", "password": "admin123", "expected": "success"},
#   {"username": "user", "password": "wrong", "expected": "fail"}
# ]

@pytest.mark.parametrize("user_data", json.load(open("test_data.json")))
def test_login_data_driven(user_data):
    """Test login with data from file."""
    result = login(user_data["username"], user_data["password"])

    if user_data["expected"] == "success":
        assert result["success"] is True
    else:
        assert result["success"] is False
```

## Practical QA Examples

### Example 1: Generate Test Users

```python
from faker import Faker

def generate_test_users(count=10):
    """Generate list of test users."""
    fake = Faker()

    users = []
    for i in range(count):
        user = {
            "id": i + 1,
            "username": f"testuser{i+1}",
            "email": fake.email(),
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "phone": fake.phone_number(),
            "address": fake.address(),
            "role": random.choice(["user", "admin", "moderator"]),
            "is_active": random.choice([True, True, False])  # More active than inactive
        }
        users.append(user)

    return users

# Generate and save
users = generate_test_users(5)

import json
with open("generated_users.json", "w") as f:
    json.dump(users, f, indent=2)

for user in users:
    print(f"{user['username']} - {user['email']}")
```

### Example 2: Test Data Factory

```python
import random

class TestDataFactory:
    """Factory for creating test data."""

    @staticmethod
    def create_user(**overrides):
        """Create a test user with optional overrides."""
        user = {
            "username": f"testuser_{random.randint(1000, 9999)}",
            "email": f"test{random.randint(1000, 9999)}@test.com",
            "age": random.randint(18, 65),
            "role": "user",
            "active": True
        }
        user.update(overrides)
        return user

    @staticmethod
    def create_product(**overrides):
        """Create a test product."""
        product = {
            "name": f"Product {random.randint(1, 100)}",
            "price": round(random.uniform(10, 1000), 2),
            "category": random.choice(["Electronics", "Clothing", "Books"]),
            "in_stock": random.choice([True, True, False])
        }
        product.update(overrides)
        return product

    @staticmethod
    def create_order(**overrides):
        """Create a test order."""
        order = {
            "order_id": f"ORD-{random.randint(10000, 99999)}",
            "status": random.choice(["pending", "processing", "shipped"]),
            "total": round(random.uniform(20, 500), 2)
        }
        order.update(overrides)
        return order

# Usage
user = TestDataFactory.create_user(username="customuser")
product = TestDataFactory.create_product(name="Custom Product")
order = TestDataFactory.create_order(status="pending")

print(user)
print(product)
print(order)
```

### Example 3: CSV Test Data Loader

```python
import csv

# Create test data file
test_data_csv = """username,password,expected_result
admin,admin123,success
user,wrongpass,fail
,,missing_fields
locked,locked123,account_locked"""

# Save test data
with open("test_credentials.csv", "w") as f:
    f.write(test_data_csv)

# Load and use
def load_test_credentials(filename):
    credentials = []
    with open(filename, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            credentials.append(row)
    return credentials

creds = load_test_credentials("test_credentials.csv")

for cred in creds:
    print(f"Testing: {cred['username']} -> Expected: {cred['expected_result']}")
```

### Example 4: Dynamic Test Data

```python
import pytest

@pytest.fixture
def unique_username():
    """Generate unique username for each test."""
    import time
    return f"testuser_{int(time.time())}"

def test_registration(unique_username):
    """Test registration with unique username."""
    result = register(username=unique_username, email="test@test.com")
    assert result["success"] is True
    assert result["username"] == unique_username
```

### Example 5: Test Data Validation

```python
def validate_test_data(data):
    """Validate test data before using it."""
    errors = []

    # Required fields
    required = ["username", "email", "password"]
    for field in required:
        if field not in data or not data[field]:
            errors.append(f"Missing required field: {field}")

    # Email format
    if "email" in data and "@" not in data.get("email", ""):
        errors.append("Invalid email format")

    # Password length
    if "password" in data and len(data.get("password", "")) < 8:
        errors.append("Password must be at least 8 characters")

    # Age validation
    if "age" in data:
        age = data.get("age")
        if not isinstance(age, int) or not (1 <= age <= 150):
            errors.append("Invalid age")

    return len(errors) == 0, errors

# Test validation
test_user = {
    "username": "testuser",
    "email": "test@example.com",
    "password": "password123",
    "age": 25
}

is_valid, errors = validate_test_data(test_user)
print(f"Valid: {is_valid}, Errors: {errors}")

invalid_user = {"username": "x", "email": "invalid"}
is_valid, errors = validate_test_data(invalid_user)
print(f"Valid: {is_valid}, Errors: {errors}")
```

## Key Concepts

| Concept | Description |
|---------|-------------|
| `random` | Generate random values |
| `Faker` | Generate realistic fake data |
| JSON/CSV | Store test data |
| `@pytest.mark.parametrize` | Data-driven tests |
| Factory pattern | Create test objects |

## Exercises

1. Generate 5 random email addresses
2. Create a CSV file with test users and load it
3. Use Faker to generate 10 test users with different locales
4. Create a test data factory class
5. Write a validation function for test data

---

*Next: Chapter 18 - Logging and Reporting*