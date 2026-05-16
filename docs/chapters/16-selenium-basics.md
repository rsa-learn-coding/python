# Chapter 16: Web Automation with Selenium

Selenium is the industry-standard tool for browser automation. Learn the basics of writing automated UI tests.

## What You'll Learn

- Set up Selenium
- Find elements
- Interact with elements
- Wait for elements
- Write basic UI tests

## Installation

```bash
pip install selenium
# Also need a browser driver (ChromeDriver for Chrome)
```

## Basic Setup

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

# Basic setup
driver = webdriver.Chrome()

# With options
options = Options()
options.add_argument("--headless")  # Run without browser
driver = webdriver.Chrome(options=options)

# Navigate
driver.get("https://example.com")

# Clean up
driver.quit()
```

## Finding Elements

```python
from selenium.webdriver.common.by import By

# Various ways to find elements
element = driver.find_element(By.ID, "username")
element = driver.find_element(By.NAME, "password")
element = driver.find_element(By.CLASS_NAME, "btn-primary")
element = driver.find_element(By.TAG_NAME, "a")
element = driver.find_element(By.LINK_TEXT, "Click Here")
element = driver.find_element(By.CSS_SELECTOR, "#submit-btn")
element = driver.find_element(By.XPATH, "//button[@type='submit']")

# Find multiple elements
elements = driver.find_elements(By.CLASS_NAME, "menu-item")
```

## Interacting with Elements

```python
# Text input
username_field = driver.find_element(By.ID, "username")
username_field.send_keys("testuser")

# Clear input
username_field.clear()

# Click button
login_btn = driver.find_element(By.ID, "login")
login_btn.click()

# Get element text
text = driver.find_element(By.CLASS_NAME, "title").text

# Get attribute
placeholder = driver.find_element(By.ID, "email").get_attribute("placeholder")

# Check if element exists
try:
    element = driver.find_element(By.ID, "error-message")
    print("Error message present")
except:
    print("No error message")
```

## Waits

```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Explicit wait
wait = WebDriverWait(driver, 10)
element = wait.until(
    EC.presence_of_element_located((By.ID, "username"))
)

# Wait for clickable
button = wait.until(
    EC.element_to_be_clickable((By.ID, "submit"))
)

# Wait for visibility
element = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "success"))
)

# Common expected conditions
EC.presence_of_element_located  # Element exists
EC.visibility_of_element_located  # Element is visible
EC.element_to_be_clickable  # Element is clickable
EC.text_to_be_present_in_element  # Text is present
```

## Practical QA Examples

### Example 1: Login Test

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def test_login():
    """Test login functionality."""
    options = Options()
    options.add_argument("--headless")

    driver = webdriver.Chrome(options=options)

    try:
        # Navigate to login page
        driver.get("https://www.saucedemo.com")

        # Enter username
        username = driver.find_element(By.ID, "user-name")
        username.send_keys("standard_user")

        # Enter password
        password = driver.find_element(By.ID, "password")
        password.send_keys("secret_sauce")

        # Click login
        login_btn = driver.find_element(By.ID, "login-button")
        login_btn.click()

        # Verify successful login
        driver.implicitly_wait(2)
        assert "inventory.html" in driver.current_url
        print("Login test passed!")

    finally:
        driver.quit()

test_login()
```

### Example 2: Page Object Model

```python
from selenium import webdriver
from selenium.webdriver.common.by import By

class LoginPage:
    """Page Object for Login page."""

    def __init__(self, driver):
        self.driver = driver

    @property
    def username_field(self):
        return self.driver.find_element(By.ID, "user-name")

    @property
    def password_field(self):
        return self.driver.find_element(By.ID, "password")

    @property
    def login_button(self):
        return self.driver.find_element(By.ID, "login-button")

    @property
    def error_message(self):
        return self.driver.find_element(By.CLASS_NAME, "error-message")

    def login(self, username, password):
        self.username_field.send_keys(username)
        self.password_field.send_keys(password)
        self.login_button.click()

# Usage
driver = webdriver.Chrome()
login_page = LoginPage(driver)

driver.get("https://www.saucedemo.com")
login_page.login("standard_user", "secret_sauce")
```

### Example 3: Form Submission Test

```python
def test_contact_form():
    """Test submitting a contact form."""
    driver = webdriver.Chrome()
    driver.get("http://example.com/contact")

    # Fill form
    driver.find_element(By.NAME, "name").send_keys("Test User")
    driver.find_element(By.NAME, "email").send_keys("test@example.com")
    driver.find_element(By.NAME, "message").send_keys("Test message")

    # Submit
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # Wait for success message
    from selenium.webdriver.support.ui import WebDriverWait
    wait = WebDriverWait(driver, 5)
    success = wait.until(
        lambda d: d.find_element(By.CLASS_NAME, "success")
    )

    assert "Thank you" in success.text

    driver.quit()
```

### Example 4: Navigation Test

```python
def test_navigation():
    """Test site navigation."""
    driver = webdriver.Chrome()
    driver.get("http://example.com")

    # Navigate to About page
    driver.find_element(By.LINK_TEXT, "About").click()

    # Wait for page load
    from selenium.webdriver.support.ui import WebDriverWait
    WebDriverWait(driver, 5).until(
        lambda d: "about" in d.current_url.lower()
    )

    assert "About" in driver.title
    print("Navigation test passed!")

    driver.quit()
```

### Example 5: Assertion Examples

```python
def test_assertions():
    """Various Selenium assertions."""
    driver = webdriver.Chrome()
    driver.get("http://example.com")

    # Assert element exists
    assert len(driver.find_elements(By.ID, "header")) > 0

    # Assert text content
    title = driver.find_element(By.TAG_NAME, "h1")
    assert title.text == "Welcome"

    # Assert element is visible
    element = driver.find_element(By.CLASS_NAME, "btn")
    assert element.is_displayed()

    # Assert element is enabled
    submit_btn = driver.find_element(By.ID, "submit")
    assert submit_btn.is_enabled()

    # Assert URL
    assert "example.com" in driver.current_url

    driver.quit()
```

## Key Concepts

| Concept | Description |
|---------|-------------|
| `webdriver` | Main Selenium interface |
| `find_element` | Find single element |
| `find_elements` | Find multiple elements |
| `By` | Locator strategies |
| `send_keys` | Type into input |
| `click` | Click element |
| `WebDriverWait` | Explicit wait |
| `quit()` | Close browser |

## Common Locators

| Strategy | Example |
|----------|---------|
| ID | `By.ID, "username"` |
| Name | `By.NAME, "email"` |
| Class | `By.CLASS_NAME, "btn"` |
| Tag | `By.TAG_NAME, "a"` |
| Link text | `By.LINK_TEXT, "Click here"` |
| CSS | `By.CSS_SELECTOR, "#submit"` |
| XPath | `By.XPATH, "//button[@type='submit']"` |

## Exercises

1. Set up Selenium with Chrome in headless mode
2. Navigate to a website and print the page title
3. Find an input field and enter text
4. Click a button and verify the result
5. Add a wait for an element to load
6. Create a Page Object for a simple page

---

*Next: Chapter 17 - Test Data Management*