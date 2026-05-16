# Chapter 15: Working with APIs

API testing is a core skill for QA engineers. This chapter covers REST API testing with Python and the requests library.

## What You'll Learn

- Make HTTP requests (GET, POST, PUT, DELETE)
- Handle headers and authentication
- Validate responses
- Test JSON APIs

## Installing Requests

```bash
pip install requests
```

## Basic HTTP Requests

```python
import requests

# GET request
response = requests.get("https://api.example.com/users")
print(response.status_code)
print(response.text)
print(response.json())

# POST request
payload = {"name": "John", "email": "john@example.com"}
response = requests.post("https://api.example.com/users", json=payload)

# PUT request
response = requests.put("https://api.example.com/users/1", json=payload)

# DELETE request
response = requests.delete("https://api.example.com/users/1")
```

## Response Handling

```python
response = requests.get("https://api.example.com/users/1")

# Status code
print(response.status_code)  # 200

# Response body
print(response.text)         # Raw text
print(response.json())       # Parsed JSON

# Headers
print(response.headers)      # All headers
print(response.headers["Content-Type"])  # Specific header

# Check success
response.ok                  # True if status < 400
response.raise_for_status()  # Raise exception for 4xx/5xx
```

## Headers and Authentication

```python
# Custom headers
headers = {
    "Authorization": "Bearer your-token",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

response = requests.get(
    "https://api.example.com/users",
    headers=headers
)

# Basic authentication
response = requests.get(
    "https://api.example.com/users",
    auth=("username", "password")
)

# Token-based authentication
token = "your-api-token"
headers = {"Authorization": f"Bearer {token}"}
response = requests.get("https://api.example.com/protected", headers=headers)
```

## Query Parameters

```python
# GET with query parameters
params = {
    "page": 1,
    "limit": 10,
    "status": "active"
}

response = requests.get("https://api.example.com/users", params=params)
# Results in: /users?page=1&limit=10&status=active
print(response.url)  # Shows the final URL
```

## Practical QA Examples

### Example 1: Complete API Test

```python
import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

class TestUsersAPI:
    """API tests for /users endpoint."""

    def test_get_all_users(self):
        """Test getting all users."""
        response = requests.get(f"{BASE_URL}/users")

        assert response.status_code == 200
        users = response.json()
        assert len(users) > 0
        assert users[0]["name"] is not None

    def test_get_single_user(self):
        """Test getting a specific user."""
        response = requests.get(f"{BASE_URL}/users/1")

        assert response.status_code == 200
        user = response.json()
        assert user["id"] == 1
        assert "@" in user["email"]

    def test_create_user(self):
        """Test creating a new user."""
        payload = {
            "name": "Test User",
            "username": "testuser",
            "email": "test@example.com"
        }

        response = requests.post(f"{BASE_URL}/users", json=payload)

        assert response.status_code == 201
        data = response.json()
        assert data["name"] == payload["name"]
        assert "id" in data

    def test_update_user(self):
        """Test updating a user."""
        payload = {"name": "Updated Name"}

        response = requests.put(f"{BASE_URL}/users/1", json=payload)

        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Updated Name"

    def test_delete_user(self):
        """Test deleting a user."""
        response = requests.delete(f"{BASE_URL}/users/1")

        assert response.status_code == 200
```

### Example 2: Authentication Tests

```python
import requests

BASE_URL = "https://api.example.com"

def test_login_success():
    """Test successful login."""
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"username": "admin", "password": "admin123"}
    )

    assert response.status_code == 200
    data = response.json()
    assert "token" in data
    assert data["token"] is not None
    assert data["expires_in"] > 0

def test_login_invalid_credentials():
    """Test login with wrong credentials."""
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"username": "admin", "password": "wrong"}
    )

    assert response.status_code == 401
    data = response.json()
    assert "error" in data

def test_protected_endpoint_with_token(self):
    """Test accessing protected endpoint."""
    # Get token
    login_response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"username": "admin", "password": "admin123"}
    )
    token = login_response.json()["token"]

    # Access protected endpoint
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{BASE_URL}/profile", headers=headers)

    assert response.status_code == 200

def test_protected_endpoint_without_token(self):
    """Test accessing protected endpoint without token."""
    response = requests.get(f"{BASE_URL}/profile")

    assert response.status_code == 401
```

### Example 3: Validation Tests

```python
import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

class TestValidation:
    """Test input validation."""

    def test_missing_required_field(self):
        """Test POST without required field."""
        # Assuming 'title' is required
        payload = {"body": "Some content"}  # Missing title

        response = requests.post(f"{BASE_URL}/posts", json=payload)

        # May return 201 (mock API) or 400 (real API)
        # Check documentation for expected behavior
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")

    def test_invalid_email_format(self):
        """Test creating user with invalid email."""
        payload = {"email": "not-an-email"}

        response = requests.post(f"{BASE_URL}/users", json=payload)

        # In real API, check for 400 status and error message
        # This mock API may accept anything
        assert response.status_code in [200, 201, 400]

    def test_string_length_validation(self):
        """Test field length limits."""
        # Long string that might exceed limit
        payload = {"title": "x" * 1000}

        response = requests.post(f"{BASE_URL}/posts", json=payload)

        # Depends on API implementation
        print(f"Status: {response.status_code}")
```

### Example 4: Error Handling

```python
import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_404_not_found():
    """Test 404 response."""
    response = requests.get(f"{BASE_URL}/users/999999")

    assert response.status_code == 404
    data = response.json()
    # Mock APIs often return empty or {}
    print(data)

def test_500_server_error():
    """Test handling server errors."""
    # This endpoint might not cause 500 in mock API
    # In real testing, you'd test endpoints known to fail
    try:
        response = requests.get(f"{BASE_URL}/error-endpoint")
        response.raise_for_status()  # Raise for status >= 400
    except requests.exceptions.HTTPError as e:
        print(f"Handled error: {e}")

def test_timeout_handling():
    """Test request timeout."""
    try:
        # Very short timeout
        response = requests.get(
            f"{BASE_URL}/users",
            timeout=0.001  # 1ms timeout
        )
    except requests.exceptions.Timeout:
        print("Request timed out as expected")

def test_connection_error():
    """Test connection errors."""
    try:
        # Invalid URL
        response = requests.get("https://invalid-domain-12345.com")
    except requests.exceptions.ConnectionError:
        print("Connection error handled")
```

### Example 5: Test Utilities

```python
import requests
import time

class APIClient:
    """Helper class for API testing."""

    def __init__(self, base_url, token=None):
        self.base_url = base_url
        self.session = requests.Session()

        if token:
            self.session.headers.update({"Authorization": f"Bearer {token}"})

    def get(self, endpoint, params=None):
        return self.session.get(f"{self.base_url}{endpoint}", params=params)

    def post(self, endpoint, data):
        return self.session.post(f"{self.base_url}{endpoint}", json=data)

    def put(self, endpoint, data):
        return self.session.put(f"{self.base_url}{endpoint}", json=data)

    def delete(self, endpoint):
        return self.session.delete(f"{self.base_url}{endpoint}")

def assert_response(response, expected_status, check_json=True):
    """Helper to assert API response."""
    assert response.status_code == expected_status, \
        f"Expected {expected_status}, got {response.status_code}"

    if check_json:
        assert response.headers.get("Content-Type", "").startswith("application/json")

    return response.json()

# Usage
client = APIClient("https://jsonplaceholder.typicode.com")

# Test
response = client.get("/users/1")
data = assert_response(response, 200)
assert data["name"] == "Leanne Graham"
```

### Example 6: Performance Testing

```python
import requests
import time

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_response_time():
    """Test API response time."""
    start = time.time()
    response = requests.get(f"{BASE_URL}/users/1")
    elapsed = time.time() - start

    assert response.status_code == 200
    assert elapsed < 1.0, f"Response took {elapsed}s, expected < 1s"
    print(f"Response time: {elapsed:.3f}s")

def test_concurrent_requests():
    """Test multiple requests."""
    times = []

    for _ in range(5):
        start = time.time()
        response = requests.get(f"{BASE_URL}/users")
        times.append(time.time() - start)

        assert response.status_code == 200

    avg_time = sum(times) / len(times)
    print(f"Average response time: {avg_time:.3f}s")
    assert avg_time < 1.0
```

## Key Concepts

| Method | Description |
|--------|-------------|
| `requests.get(url, params)` | GET request |
| `requests.post(url, json)` | POST with JSON body |
| `requests.put(url, json)` | PUT to update |
| `requests.delete(url)` | DELETE resource |
| `response.status_code` | HTTP status |
| `response.json()` | Parse JSON |
| `response.headers` | Response headers |

## Exercises

1. Make a GET request to a public API and print the response
2. POST a new user and verify the response
3. Test login with valid and invalid credentials
4. Test that a protected endpoint returns 401 without auth
5. Create an API client class for a public API

---

*Next: Chapter 16 - Web Automation with Selenium*