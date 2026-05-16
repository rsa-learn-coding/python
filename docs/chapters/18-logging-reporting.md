# Chapter 18: Logging and Reporting

Logging and reporting are essential for understanding test execution and debugging failures.

## What You'll Learn

- Use Python's logging module
- Create custom loggers
- Generate test reports
- pytest reporting

## Basic Logging

```python
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Log messages
logging.debug("Debug message")
logging.info("Info message")
logging.warning("Warning message")
logging.error("Error message")
logging.critical("Critical message")
```

## Logging Levels

| Level | Description |
|-------|-------------|
| DEBUG | Detailed debug info |
| INFO | General information |
| WARNING | Warning (non-critical) |
| ERROR | Error (functional issue) |
| CRITICAL | Critical (system issue) |

## Custom Logger

```python
import logging

# Create logger
logger = logging.getLogger("test_automation")
logger.setLevel(logging.DEBUG)

# Create handler
handler = logging.StreamHandler()
handler.setLevel(logging.DEBUG)

# Create formatter
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)

# Add handler to logger
logger.addHandler(handler)

# Use logger
logger.info("Test started")
logger.debug("Test data: username=test")
logger.error("Test failed")
```

## Log to File

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('test_execution.log'),
        logging.StreamHandler()
    ]
)

logging.info("This goes to both console and file")
```

## pytest Logging

```bash
# Run pytest with logging
pytest -v --log-cli-level=INFO
pytest -v --log-file=test.log
```

```python
import logging
import pytest

# Configure logging for tests
def pytest_configure(config):
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(message)s'
    )

def test_with_logging():
    logging.info("Test execution started")
    result = some_function()
    logging.info(f"Result: {result}")
    assert result is not None
```

## Test Reports

### pytest-html Report

```bash
pip install pytest-html
pytest --html=report.html
```

### Built-in pytest Options

```bash
pytest -v              # Verbose
pytest -v --tb=short  # Shorter traceback
pytest -v -s           # Show print statements
```

## Practical QA Examples

### Example 1: Structured Logging

```python
import logging
from datetime import datetime

class TestLogger:
    """Test execution logger."""

    def __init__(self, test_name):
        self.test_name = test_name
        self.logger = logging.getLogger(test_name)
        self.start_time = None

    def start(self):
        self.start_time = datetime.now()
        self.logger.info(f"Starting test: {self.test_name}")

    def log_step(self, step, details=""):
        self.logger.info(f"Step: {step} {details}")

    def log_result(self, status, details=""):
        duration = (datetime.now() - self.start_time).total_seconds()
        self.logger.info(f"Result: {status} (Duration: {duration:.2f}s) {details}")

# Usage
def test_example():
    logger = TestLogger("test_login")

    logger.start()
    logger.log_step("Enter username", "(admin)")
    logger.log_step("Enter password", "***")
    logger.log_step("Click login")

    logger.log_result("PASS", "All assertions passed")

test_example()
```

### Example 2: Test Execution Report

```python
import json
from datetime import datetime
from collections import defaultdict

class TestReport:
    """Generate test execution report."""

    def __init__(self):
        self.results = []
        self.start_time = None

    def start_suite(self, name):
        self.start_time = datetime.now()
        self.current_suite = name

    def add_result(self, test_id, name, status, message="", duration=0):
        self.results.append({
            "test_id": test_id,
            "name": name,
            "status": status,
            "message": message,
            "duration": duration,
            "timestamp": datetime.now().isoformat()
        })

    def generate_summary(self):
        total = len(self.results)
        passed = sum(1 for r in self.results if r["status"] == "PASS")
        failed = sum(1 for r in self.results if r["status"] == "FAIL")
        skipped = sum(1 for r in self.results if r["status"] == "SKIP")

        return {
            "total": total,
            "passed": passed,
            "failed": failed,
            "skipped": skipped,
            "pass_rate": (passed/total*100) if total > 0 else 0
        }

    def save_json(self, filename="test_report.json"):
        report = {
            "summary": self.generate_summary(),
            "results": self.results,
            "generated": datetime.now().isoformat()
        }
        with open(filename, "w") as f:
            json.dump(report, f, indent=2)

    def print_summary(self):
        summary = self.generate_summary()
        print(f"\n{'='*50}")
        print(f"Test Execution Summary")
        print(f"{'='*50}")
        print(f"Total: {summary['total']}")
        print(f"Passed: {summary['passed']} ({summary['pass_rate']:.1f}%)")
        print(f"Failed: {summary['failed']}")
        print(f"Skipped: {summary['skipped']}")
        print(f"{'='*50}\n")

# Usage
report = TestReport()
report.start_suite("Smoke Tests")

report.add_result("TC001", "Login", "PASS", "", 1.2)
report.add_result("TC002", "Logout", "PASS", "", 0.8)
report.add_result("TC003", "Search", "FAIL", "Timeout after 30s", 30.0)
report.add_result("TC004", "Filter", "SKIP", "Not implemented", 0)

report.print_summary()
report.save_json()
```

### Example 3: Logging with Context Manager

```python
import logging
import time

class LogContext:
    """Context manager for logging test execution."""

    def __init__(self, test_name, logger=None):
        self.test_name = test_name
        self.logger = logger or logging.getLogger(__name__)
        self.start_time = None

    def __enter__(self):
        self.start_time = time.time()
        self.logger.info(f"=== Starting: {self.test_name} ===")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        duration = time.time() - self.start_time

        if exc_type is None:
            self.logger.info(f"=== Passed: {self.test_name} ({duration:.2f}s) ===")
        else:
            self.logger.error(f"=== Failed: {self.test_name} ({duration:.2f}s) ===")
            self.logger.error(f"Error: {exc_val}")

        return False  # Don't suppress exception

# Usage
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

with LogContext("test_login", logger):
    # Test steps here
    login("admin", "password")
    assert "dashboard" in get_current_url()

with LogContext("test_invalid_login", logger):
    login("admin", "wrong")
    assert get_error_message() == "Invalid credentials"
```

### Example 4: pytest with Custom Report

```python
# conftest.py
import pytest
import json
from datetime import datetime

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to capture test results."""
    outcome = yield
    result = outcome.get_result()

    # Store results for later
    if not hasattr(item, 'test_results'):
        item.test_results = []

    item.test_results.append({
        "when": result.when,
        "outcome": result.outcome,
        "error": str(result.longrepr) if result.failed else None
    })

def pytest_terminal_summary(terminalreporter, exitstatus, config):
    """Add custom summary at the end."""
    terminalreporter.write_sep("=", "Custom Test Summary")

    stats = terminalreporter.stats
    terminalreporter.write_line(f"Passed: {len(stats.get('passed', []))}")
    terminalreporter.write_line(f"Failed: {len(stats.get('failed', []))}")
```

### Example 5: JSON Test Results

```python
import json
import os

class JsonReporter:
    """Generate JSON test report."""

    def __init__(self, output_dir="reports"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        self.results = []

    def add_test(self, name, status, duration, error=None):
        self.results.append({
            "name": name,
            "status": status,
            "duration": duration,
            "error": error,
            "timestamp": datetime.now().isoformat()
        })

    def save(self, filename="results.json"):
        report = {
            "total": len(self.results),
            "passed": sum(1 for r in self.results if r["status"] == "passed"),
            "failed": sum(1 for r in self.results if r["status"] == "failed"),
            "tests": self.results
        }

        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, "w") as f:
            json.dump(report, f, indent=2)

        print(f"Report saved to {filepath}")

# Usage in test
reporter = JsonReporter()

reporter.add_test("test_login", "passed", 1.5)
reporter.add_test("test_logout", "passed", 0.8)
reporter.add_test("test_search", "failed", 2.1, "Element not found")

reporter.save()
```

## Best Practices

1. **Use appropriate log levels** — INFO for flow, ERROR for failures
2. **Include context** — Test name, step, data in logs
3. **Log to file** — Persist logs for later analysis
4. **Use markers** — `@pytest.mark.logging` for logging-specific tests
5. **Generate reports** — JSON/HTML for automation

## Exercises

1. Configure logging to write to a file
2. Create a logger that includes test name in each message
3. Generate a JSON report with test results
4. Add logging to an existing test
5. Create a custom summary reporter

---

## Congratulations!

You've completed the Python for QA Test Automation course. You now have a solid foundation in Python programming with specific application to test automation.

## What's Next?

- Practice with real projects
- Explore pytest plugins (pytest-html, pytest-xdist)
- Learn more about Selenium WebDriver
- Explore API testing with tools like Postman
- Learn about CI/CD integration (GitHub Actions, Jenkins)

## Keep Learning

- Read documentation: docs.python.org, selenium.dev, docs.pytest.org
- Practice: LeetCode, HackerRank
- Contribute: Open source test frameworks

*Happy testing!*