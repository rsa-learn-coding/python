# Chapter 11: Modules and Packages

Modules and packages help organize code and use external libraries — essential for leveraging testing frameworks like pytest, Selenium, and requests.

## What You'll Learn

- Import modules
- Create your own modules
- Use pip for external packages
- Virtual environments

## Importing Modules

```python
# Import entire module
import math
print(math.sqrt(16))  # 4.0

# Import specific items
from math import sqrt, pi
print(sqrt(16))  # 4.0
print(pi)       # 3.141592653589793

# Import with alias
import requests as req
from selenium import webdriver as wd
```

## Standard Library Modules

```python
import os          # File system operations
import sys         # System operations
import datetime    # Date and time
import json        # JSON handling
import random      # Random numbers
import re          # Regular expressions

# Example: datetime
print(datetime.datetime.now())

# Example: random
print(random.randint(1, 10))
print(random.choice(["TC001", "TC002", "TC003"]))
```

## Installing External Packages

```bash
# Install via pip
pip install pytest
pip install requests
pip install selenium
pip install pandas

# Install from requirements file
pip install -r requirements.txt

# Check installed packages
pip list
```

## Creating Your Own Module

```python
# my_module.py
def validate_email(email):
    """Validate email format."""
    return "@" in email and "." in email

def format_test_name(name):
    """Format test name to standard format."""
    return name.strip().replace(" ", "_").lower()

class TestResult:
    """Test result class."""
    def __init__(self, test_id, status):
        self.test_id = test_id
        self.status = status
```

```python
# Use the module
import my_module

if my_module.validate_email("test@example.com"):
    print("Valid email")

result = my_module.TestResult("TC001", "Pass")
```

## Package Structure

```
mypackage/
    __init__.py
    helpers.py
    utils.py
    tests/
        __init__.py
        test_helpers.py
```

```python
# Import from package
from mypackage import helpers
from mypackage.utils import format_name

from mypackage.tests import test_helpers
```

## Using pip and requirements.txt

```text
# requirements.txt
pytest>=7.0.0
requests>=2.28.0
selenium>=4.0.0
pytest-html>=3.1.0
```

```bash
# Install all dependencies
pip install -r requirements.txt

# Generate requirements from current env
pip freeze > requirements.txt
```

## Virtual Environments

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Deactivate
deactivate

# Install packages in venv
pip install pytest

# Remove venv
rm -rf venv  # Mac/Linux
Remove-Item -Recurse -Force venv  # Windows
```

## Practical QA Examples

### Example 1: Organize Test Utilities

```python
# helpers/__init__.py
# helpers/api_helper.py

import requests

class APIHelper:
    """Helper for API testing."""

    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        return requests.get(url)

    def post(self, endpoint, data):
        url = f"{self.base_url}{endpoint}"
        return requests.post(url, json=data)
```

```python
# Use the helper
from helpers.api_helper import APIHelper

api = APIHelper("https://api.example.com")
response = api.get("/users")
print(response.status_code)
```

### Example 2: Use Common Testing Libraries

```python
# Use requests for API testing
import requests

def test_api_endpoint():
    response = requests.get("https://jsonplaceholder.typicode.com/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Leanne Graham"

# Use random for test data generation
import random
import string

def generate_random_email():
    username = ''.join(random.choices(string.ascii_lowercase, k=8))
    return f"{username}@test.com"

print(generate_random_email())  # e.g., "abc12345@test.com"
```

### Example 3: Check Package Versions

```python
import sys

# Check Python version
print(f"Python version: {sys.version}")

# Check installed packages
import importlib

def check_package(package_name):
    """Check if package is installed."""
    try:
        module = importlib.import_module(package_name)
        version = getattr(module, "__version__", "unknown")
        print(f"{package_name}: {version}")
    except ImportError:
        print(f"{package_name}: NOT INSTALLED")

check_package("pytest")
check_package("requests")
check_package("selenium")
```

### Example 4: Create a Reusable Test Runner

```python
# test_runner.py
import sys
import subprocess

def run_tests(test_file, verbose=True):
    """Run pytest on a specific test file."""
    cmd = ["pytest", test_file]
    if verbose:
        cmd.append("-v")

    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr

# Usage
if __name__ == "__main__":
    code, stdout, stderr = run_tests("tests/test_api.py")
    print(stdout)
    if code == 0:
        print("All tests passed!")
    else:
        print("Tests failed!")
```

## Key Takeaways

| Concept | Description |
|---------|-------------|
| Module | A single .py file |
| Package | Directory with __init__.py |
| Import | Bring code from another module |
| pip | Package installer |
| venv | Virtual environment |
| requirements.txt | List of dependencies |

## Exercises

1. Create a module with helper functions and import it
2. Install pytest and verify it works with `pip list`
3. Create a requirements.txt file with common testing packages
4. Use the `os` module to list files in a directory
5. Create a virtual environment and install a package

---

*Next: Chapter 12 - Object-Oriented Programming*