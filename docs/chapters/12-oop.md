# Chapter 12: Object-Oriented Programming

OOP helps organize code into reusable components — perfect for Page Object Models in UI automation and API client wrappers.

## What You'll Learn

- Classes and objects
- Attributes and methods
- Inheritance
- Properties and encapsulation

## Creating Classes

```python
class TestCase:
    """Represents a test case."""

    # Class attribute (shared by all instances)
    status = "Not Run"

    # Constructor (initialize object)
    def __init__(self, test_id, name):
        # Instance attributes (unique to each instance)
        self.test_id = test_id
        self.name = name
        self.result = None

    # Instance method
    def run(self):
        self.result = "Pass"
        return self.result

    def __str__(self):
        return f"{self.test_id}: {self.name} - {self.result}"

# Create instances
tc1 = TestCase("TC001", "Login")
tc2 = TestCase("TC002", "Logout")

tc1.run()
print(tc1)  # TC001: Login - Pass
```

## Methods

```python
class TestCase:
    def __init__(self, test_id, name, priority="Medium"):
        self.test_id = test_id
        self.name = name
        self.priority = priority
        self.result = None

    def run(self):
        """Run the test."""
        print(f"Running {self.test_id}: {self.name}")
        self.result = "Pass"
        return self.result

    def get_summary(self):
        """Get test summary."""
        return f"{self.test_id} - {self.name} ({self.priority}): {self.result}"

# Usage
tc = TestCase("TC001", "Login", "High")
tc.run()
print(tc.get_summary())
```

## Inheritance

```python
# Base class
class TestCase:
    def __init__(self, test_id, name):
        self.test_id = test_id
        self.name = name
        self.result = None

    def run(self):
        self.result = "Pass"
        return self.result

# Subclass - extends base class
class APITestCase(TestCase):
    def __init__(self, test_id, name, endpoint, method):
        super().__init__(test_id, name)  # Call parent constructor
        self.endpoint = endpoint
        self.method = method

    def run(self):
        print(f"Calling {self.method} {self.endpoint}")
        return super().run()  # Call parent method

# Usage
api_test = APITestCase("TC001", "Get Users", "/api/users", "GET")
result = api_test.run()
print(result)
```

## Practical QA Examples

### Example 1: Page Object Model (Selenium)

```python
class LoginPage:
    """Page Object for Login page."""

    def __init__(self, driver):
        self.driver = driver

    def load(self):
        self.driver.get("https://example.com/login")

    def enter_username(self, username):
        self.driver.find_element("id", "username").send_keys(username)

    def enter_password(self, password):
        self.driver.find_element("id", "password").send_keys(password)

    def click_login(self):
        self.driver.find_element("id", "login-btn").click()

    def login(self, username, password):
        """Perform complete login."""
        self.load()
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        return self.driver.find_element("class", "error").text
```

### Example 2: API Client Wrapper

```python
import requests

class APIClient:
    """Wrapper for API testing."""

    def __init__(self, base_url, token=None):
        self.base_url = base_url
        self.token = token
        self.session = requests.Session()

        if token:
            self.session.headers.update({"Authorization": f"Bearer {token}"})

    def get(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        return self.session.get(url)

    def post(self, endpoint, data):
        url = f"{self.base_url}{endpoint}"
        return self.session.post(url, json=data)

    def put(self, endpoint, data):
        url = f"{self.base_url}{endpoint}"
        return self.session.put(url, json=data)

    def delete(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        return self.session.delete(url)

# Usage
api = APIClient("https://api.example.com", "your-token")
response = api.get("/users")
print(response.status_code)
```

### Example 3: Test Data Builder

```python
class TestUserBuilder:
    """Builder pattern for test users."""

    def __init__(self):
        self._username = "testuser"
        self._email = "test@test.com"
        self._role = "user"
        self._active = True

    def with_username(self, username):
        self._username = username
        return self  # Return self for chaining

    def with_email(self, email):
        self._email = email
        return self

    def with_role(self, role):
        self._role = role
        return self

    def with_active(self, active):
        self._active = active
        return self

    def build(self):
        return {
            "username": self._username,
            "email": self._email,
            "role": self._role,
            "active": self._active
        }

# Usage - chain methods
user = (TestUserBuilder()
        .with_username("john")
        .with_email("john@example.com")
        .with_role("admin")
        .build())

print(user)
```

### Example 4: Test Result Aggregator

```python
class TestResult:
    """Individual test result."""

    def __init__(self, test_id, name, status, message=""):
        self.test_id = test_id
        self.name = name
        self.status = status  # Pass, Fail, Skip
        self.message = message

class TestSuiteResults:
    """Aggregate test results."""

    def __init__(self, name):
        self.name = name
        self.results = []

    def add_result(self, result):
        self.results.append(result)

    def get_pass_count(self):
        return sum(1 for r in self.results if r.status == "Pass")

    def get_fail_count(self):
        return sum(1 for r in self.results if r.status == "Fail")

    def get_failures(self):
        return [r for r in self.results if r.status == "Fail"]

    def print_summary(self):
        total = len(self.results)
        passed = self.get_pass_count()
        failed = self.get_fail_count()

        print(f"\n{'='*50}")
        print(f"Test Suite: {self.name}")
        print(f"Total: {total}")
        print(f"Passed: {passed} ({passed/total*100:.1f}%)")
        print(f"Failed: {failed} ({failed/total*100:.1f}%)")

        if failed > 0:
            print("\nFailures:")
            for f in self.get_failures():
                print(f"  - {f.test_id}: {f.name}")
                if f.message:
                    print(f"    {f.message}")
        print(f"{'='*50}\n")

# Usage
suite = TestSuiteResults("Smoke Tests")
suite.add_result(TestResult("TC001", "Login", "Pass"))
suite.add_result(TestResult("TC002", "Logout", "Pass"))
suite.add_result(TestResult("TC003", "Search", "Fail", "Timeout"))
suite.print_summary()
```

### Example 5: Config Manager

```python
class ConfigManager:
    """Manage test configuration."""

    _instance = None  # Singleton pattern

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.config = {}
        return cls._instance

    def set(self, key, value):
        self.config[key] = value

    def get(self, key, default=None):
        return self.config.get(key, default)

    def load_from_dict(self, config_dict):
        self.config.update(config_dict)

# Usage - same instance everywhere
config1 = ConfigManager()
config1.set("base_url", "https://api.example.com")

config2 = ConfigManager()
print(config2.get("base_url"))  # https://api.example.com
```

## Key Concepts

| Concept | Description |
|---------|-------------|
| Class | Blueprint for creating objects |
| Object | Instance of a class |
| Attribute | Variable belonging to class/object |
| Method | Function belonging to class/object |
| Inheritance | Child class inherits from parent |
| `__init__` | Constructor method |
| `self` | Reference to current instance |
| `super()` | Reference to parent class |

## Exercises

1. Create a `TestCase` class with attributes for id, name, status
2. Create a `PageObject` base class and extend it for a specific page
3. Create a builder class for test user data
4. Create an API client class with get/post methods
5. Create a TestResult class with method to check if test passed

---

*Next: Chapter 13 - Testing with pytest*