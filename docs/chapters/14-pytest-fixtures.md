# Chapter 14: pytest Fixtures and Parametrization

Fixtures and parametrization make tests scalable, maintainable, and DRY (Don't Repeat Yourself).

## What You'll Learn

- Create and use fixtures
- Fixture scopes
- Parametrize tests
- Multiple fixtures

## Basic Fixtures

```python
import pytest

# Define a fixture
@pytest.fixture
def test_data():
    """Return test data for tests."""
    return {
        "username": "testuser",
        "email": "test@example.com",
        "age": 25
    }

# Use fixture in test
def test_user_creation(test_data):
    """Test creating user with fixture data."""
    user = create_user(test_data)
    assert user["username"] == "testuser"
    assert user["email"] == "test@example.com"
```

## Fixtures with Setup/Teardown

```python
@pytest.fixture
def test_user():
    """Create user, use in test, cleanup after."""
    # Setup
    user = create_test_user("testuser")
    print(f"Created user: {user['id']}")

    yield user  # Test runs here

    # Teardown
    delete_test_user(user["id"])
    print("Cleaned up user")

def test_user_exists(test_user):
    """Test using the user."""
    assert test_user["username"] == "testuser"
```

## Fixture Scopes

```python
# Function scope (default) - runs for each test
@pytest.fixture
def quick_setup():
    return "quick"

# Class scope - runs once per test class
@pytest.fixture(scope="class")
def browser_setup():
    # Setup browser once
    driver = setup_driver()
    yield driver
    driver.quit()

# Module scope - runs once per module
@pytest.fixture(scope="module")
def api_client():
    # One client for all tests in module
    return APIClient("https://api.example.com")

# Session scope - runs once for entire test session
@pytest.fixture(scope="session")
def test_environment():
    return {"env": "staging", "region": "us-west"}
```

## Multiple Fixtures

```python
@pytest.fixture
def valid_credentials():
    return {"username": "admin", "password": "admin123"}

@pytest.fixture
def api_client():
    return APIClient("https://api.example.com")

def test_login_with_fixtures(valid_credentials, api_client):
    """Test using multiple fixtures."""
    response = api_client.post("/login", valid_credentials)
    assert response.status_code == 200
```

## Parametrization

```python
import pytest

# Parametrize a test function
@pytest.mark.parametrize("input,expected", [
    (2, 4),      # 2 squared
    (3, 9),      # 3 squared
    (5, 25),     # 5 squared
    (10, 100),   # 10 squared
])
def test_square(input, expected):
    """Test squaring numbers."""
    assert input ** 2 == expected

# Multiple parameters
@pytest.mark.parametrize("username,password,expected_status", [
    ("admin", "admin123", 200),
    ("user", "pass", 401),
    ("", "", 400),
])
def test_login_params(username, password, expected_status):
    """Test login with various credentials."""
    response = login(username, password)
    assert response.status_code == expected_status
```

## Practical QA Examples

### Example 1: API Test Fixtures

```python
import pytest

@pytest.fixture
def api_base_url():
    return "https://jsonplaceholder.typicode.com"

@pytest.fixture
def api_client(api_base_url):
    return APIClient(api_base_url)

@pytest.fixture
def sample_post():
    return {
        "title": "Test Post",
        "body": "Test content",
        "userId": 1
    }

# Tests using fixtures
def test_get_posts(api_client):
    response = api_client.get("/posts")
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_create_post(api_client, sample_post):
    response = api_client.post("/posts", sample_post)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == sample_post["title"]
```

### Example 2: Database Test Fixtures

```python
@pytest.fixture(scope="session")
def db_connection():
    """Create database connection for all tests."""
    conn = connect_to_db("test_db")
    yield conn
    conn.close()

@pytest.fixture
def clean_user_table(db_connection):
    """Clean user table before each test."""
    db_connection.execute("DELETE FROM users")
    yield
    # Can also clean after if needed

def test_create_user(db_connection, clean_user_table):
    """Test creating user."""
    db_connection.execute("INSERT INTO users (name) VALUES ('Test')")
    result = db_connection.execute("SELECT * FROM users")
    assert len(result) == 1
```

### Example 3: Browser Fixture (Selenium)

```python
@pytest.fixture(scope="function")
def browser():
    """Setup and teardown browser for each test."""
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)

    yield driver

    driver.quit()

def test_login_page(browser):
    """Test login page using browser fixture."""
    browser.get("https://example.com/login")
    assert "Login" in browser.title
```

### Example 4: Comprehensive Parametrization

```python
# Test data for parametrization
TEST_CASES = [
    # (test_id, input, expected, description)
    ("TC001", "admin", True, "Valid admin user"),
    ("TC002", "user", True, "Regular user"),
    ("TC003", "", False, "Empty username"),
    ("TC004", "   ", False, "Whitespace only"),
]

@pytest.mark.parametrize("test_id,input_val,expected,desc", TEST_CASES)
def test_username_validation(test_id, input_val, expected, desc):
    """Test username validation with various inputs."""
    result = validate_username(input_val)
    assert result is expected, f"Failed: {desc}"
```

### Example 5: Fixture Factory

```python
@pytest.fixture
def create_test_user():
    """Factory fixture to create multiple test users."""
    created_users = []

    def _create_user(username="testuser"):
        user = {"username": username, "id": len(created_users) + 1}
        created_users.append(user)
        return user

    yield _create_user

    # Cleanup all created users
    for user in created_users:
        delete_user(user["id"])

# Usage in tests
def test_create_single_user(create_test_user):
    user = create_test_user("alice")
    assert user["username"] == "alice"

def test_create_multiple_users(create_test_user):
    user1 = create_test_user()
    user2 = create_test_user()
    assert user1["id"] != user2["id"]
```

### Example 6: Conditional Fixture

```python
import pytest

@pytest.fixture
def browser(request):
    """Choose browser based on marker."""
    if request.config.getoption("--browser") == "chrome":
        return create_chrome_driver()
    elif request.config.getoption("--browser") == "firefox":
        return create_firefox_driver()
    else:
        raise ValueError("Unknown browser")

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")

@pytest.mark.browser("chrome")
def test_something(browser):
    pass
```

## Key Concepts

| Concept | Description |
|---------|-------------|
| `@pytest.fixture` | Decorator to create a fixture |
| `yield` | Split setup and teardown |
| `scope` | How often fixture runs |
| `@pytest.mark.parametrize` | Run test multiple times |
| Factory fixture | Fixture that creates objects on demand |

## Exercises

1. Create a fixture that provides test data and use it in tests
2. Create a fixture with setup and teardown that prints messages
3. Use parametrize to test login with 5 different credentials
4. Create a session-scoped fixture for test environment configuration
5. Create a factory fixture that can create multiple users

---

*Next: Chapter 15 - Working with APIs*