# Chapter 13: Testing with pytest

pytest is the most popular Python testing framework. It's simple, powerful, and widely used in QA automation.

## What You'll Learn

- Write your first test
- Test discovery
- Assertions
- Running tests
- Test organization

## Your First Test

```python
# test_example.py

def test_addition():
    """Simple test for addition."""
    result = 2 + 2
    assert result == 4

def test_string_operations():
    """Test string methods."""
    text = "hello world"
    assert text.upper() == "HELLO WORLD"
    assert text.split() == ["hello", "world"]
```

## Running Tests

```bash
# Run all tests
pytest

# Run specific file
pytest test_example.py

# Run with verbose output
pytest -v

# Run with detailed output
pytest -vv

# Run specific test
pytest test_example.py::test_addition

# Run tests matching pattern
pytest -k "test_add"
```

## Assertions

```python
def test_assertions():
    # Equality
    assert 1 + 1 == 2

    # Inequality
    assert 10 > 5
    assert 5 < 10

    # Boolean
    assert True
    assert not False

    # String checks
    assert "hello" in "hello world"
    assert "example" not in "test"

    # Collection checks
    assert len([1, 2, 3]) == 3
    assert "key" in {"key": "value"}

    # Multiple assertions in one
    a = 5
    b = 10
    assert a < b, "a should be less than b"
```

## Test Functions

```python
# test_login.py

def test_login_success():
    """Test successful login."""
    # Arrange
    username = "admin"
    password = "admin123"

    # Act
    result = login(username, password)

    # Assert
    assert result["success"] is True
    assert result["token"] is not None

def test_login_invalid_password():
    """Test login with wrong password."""
    result = login("admin", "wrong")

    assert result["success"] is False
    assert result["error"] == "Invalid credentials"

def test_login_missing_fields():
    """Test login with missing fields."""
    result = login("", "")

    assert result["success"] is False
    assert "required" in result["error"].lower()
```

## Test Classes

```python
# test_calculator.py

class TestCalculator:
    """Test Calculator class."""

    def test_add(self):
        assert 2 + 2 == 4

    def test_subtract(self):
        assert 5 - 3 == 2

    def test_multiply(self):
        assert 3 * 4 == 12

    def test_divide(self):
        assert 10 / 2 == 5

    def test_divide_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            result = 10 / 0
```

## Using pytest Features

```python
import pytest

def test_with_fixture(setup_data):
    """Test using a fixture."""
    assert setup_data is not None

def test_mark_examples():
    """Test with markers."""
    pass

@pytest.mark.skip(reason="Not implemented yet")
def test_not_ready():
    pass

@pytest.mark.xfail(reason="Known issue")
def test_known_failure():
    assert False
```

## Practical QA Examples

### Example 1: API Test

```python
import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_users():
    """Test GET request to users endpoint."""
    response = requests.get(f"{BASE_URL}/users")

    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    assert data[0]["name"] == "Leanne Graham"

def test_get_single_user():
    """Test getting a single user."""
    response = f"{BASE_URL}/users/1"
    response = requests.get(response)

    assert response.status_code == 200
    user = response.json()
    assert user["id"] == 1
    assert "@" in user["email"]

def test_create_post():
    """Test POST request to create a post."""
    payload = {
        "title": "Test Post",
        "body": "This is a test post",
        "userId": 1
    }

    response = requests.post(f"{BASE_URL}/posts", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Post"
    assert "id" in data
```

### Example 2: Test Data Validation

```python
def test_email_validation():
    """Test email validation function."""
    valid_emails = [
        "test@example.com",
        "user.name@domain.org",
        "user+tag@example.co.uk"
    ]

    for email in valid_emails:
        assert validate_email(email), f"Should accept {email}"

def test_invalid_emails():
    """Test that invalid emails are rejected."""
    invalid_emails = [
        "not-an-email",
        "@example.com",
        "test@",
        "test@.com"
    ]

    for email in invalid_emails:
        assert not validate_email(email), f"Should reject {email}"

def validate_email(email):
    """Simple email validation."""
    return "@" in email and "." in email.split("@")[-1]
```

### Example 3: Test Case from Requirements

```python
"""
Requirements: Login Feature
1. Valid credentials should redirect to dashboard
2. Invalid password should show error message
3. Missing credentials should show validation error
"""

def test_login_valid_credentials():
    """Verify login with valid credentials."""
    result = login("admin", "admin123")

    assert result["redirect"] == "/dashboard"
    assert result["success"] is True

def test_login_invalid_password():
    """Verify login with wrong password shows error."""
    result = login("admin", "wrong")

    assert result["success"] is False
    assert "error" in result
    assert "password" in result["error"].lower()

def test_login_missing_username():
    """Verify login without username shows error."""
    result = login("", "password")

    assert result["success"] is False
    assert "required" in result["error"].lower()
```

### Example 4: Parametrized Tests

```python
import pytest

@pytest.mark.parametrize("input,expected", [
    ("2+2", 4),
    ("3+3", 6),
    ("10+5", 15),
])
def test_calculator_add(input, expected):
    """Test addition with multiple inputs."""
    a, b = input.split("+")
    result = int(a) + int(b)
    assert result == expected

@pytest.mark.parametrize("username,password,expected", [
    ("admin", "admin123", True),
    ("user", "pass", False),
    ("", "", False),
])
def test_login_params(username, password, expected):
    """Test login with different credentials."""
    result = login(username, password)
    assert result["success"] == expected
```

### Example 5: Setup and Teardown

```python
import pytest

# Setup before all tests in module
@pytest.fixture(scope="module")
def api_client():
    """Create API client for tests."""
    return APIClient("https://api.example.com")

# Setup before each test
@pytest.fixture
def test_user():
    """Create a test user for each test."""
    user = create_test_user()
    yield user  # Test runs here
    cleanup_test_user(user)  # Cleanup after

def test_create_user(api_client):
    """Test creating a user."""
    response = api_client.post("/users", {"name": "Test"})
    assert response.status_code == 201

def test_get_user(test_user):
    """Test getting a user."""
    assert test_user["name"] is not None
```

## Key pytest Commands

| Command | Description |
|---------|-------------|
| `pytest` | Run all tests |
| `pytest -v` | Verbose mode |
| `pytest -k "pattern"` | Run tests matching pattern |
| `pytest --collect-only` | List tests without running |
| `pytest -x` | Stop on first failure |
| `pytest --tb=short` | Shorter traceback |

## Exercises

1. Write a test that checks if a number is positive
2. Write tests for a login function (success, failure, missing fields)
3. Run pytest on your test file and verify results
4. Add parametrization to test with multiple test cases
5. Create a test class for testing a calculator

---

*Next: Chapter 14 - pytest Fixtures and Parametrization*