# Python for QA Test Automation

Welcome to the Python learning curriculum designed specifically for QA engineers transitioning into test automation.

## Course Overview

This curriculum takes you from Python basics to building your first automated test frameworks. All examples are practical and relevant to QA work — think test data handling, API testing, web automation, and test reporting.

## Chapters

| Chapter | Topic | Description |
|---------|-------|-------------|
| 01 | [Variables and Data Types](./docs/chapters/01-variables-data-types.md) | Learn Python's building blocks — strings, numbers, booleans, and how to use them effectively |
| 02 | [Operators and Expressions](./docs/chapters/02-operators-expressions.md) | Master arithmetic, comparison, and logical operations |
| 03 | [Control Flow](./docs/chapters/03-control-flow.md) | Make decisions with if/elif/else and loop with for/while |
| 04 | [Functions](./docs/chapters/04-functions.md) | Write reusable code blocks with parameters and return values |
| 05 | [Data Structures - Lists](./docs/chapters/05-lists.md) | Store and manipulate collections of test data |
| 06 | [Data Structures - Dictionaries](./docs/chapters/06-dictionaries.md) | Work with key-value pairs for test configurations |
| 07 | [Data Structures - Sets and Tuples](./docs/chapters/07-sets-tuples.md) | Understand immutable sequences and unique collections |
| 08 | [Strings and Formatting](./docs/chapters/08-strings-formatting.md) | Handle test output, logging, and report generation |
| 09 | [File I/O](./docs/chapters/09-file-io.md) | Read/write test data files, CSV, JSON |
| 10 | [Exception Handling](./docs/chapters/10-exception-handling.md) | Handle errors gracefully in your test scripts |
| 11 | [Modules and Packages](./docs/chapters/11-modules-packages.md) | Organize code and use external libraries |
| 12 | [Object-Oriented Programming](./docs/chapters/12-oop.md) | Build test page objects and reusable components |
| 13 | [Testing with pytest](./docs/chapters/13-pytest-intro.md) | Write your first automated tests |
| 14 | [pytest Fixtures and Parametrization](./docs/chapters/14-pytest-fixtures.md) | Advanced pytest patterns for scalable tests |
| 15 | [Working with APIs](./docs/chapters/15-api-testing.md) | REST API testing with Python |
| 16 | [Web Automation with Selenium](./docs/chapters/16-selenium-basics.md) | Browser automation fundamentals |
| 17 | [Test Data Management](./docs/chapters/17-test-data.md) | Generate and handle test data |
| 18 | [Logging and Reporting](./docs/chapters/18-logging-reporting.md) | Capture test results and generate reports |

## Prerequisites

- Basic understanding of programming concepts
- Python 3.8+ installed
- A code editor (VS Code recommended)

## How to Use This Course

1. Read each chapter sequentially
2. Try the code examples in your local environment
3. Complete the exercises at the end of each chapter
4. Apply concepts to your current QA workflows

## Quick Start

```powershell
# Clone and setup
git clone <this-repo>
cd learningpython

# Create virtual environment (if not already created)
python -m venv .venv

# Activate virtual environment
# Windows PowerShell:
.venv\Scripts\Activate.ps1

# Windows CMD:
.venv\Scripts\activate.bat

# macOS / Linux:
source .venv/bin/activate

# Verify activation (should show (.venv) in prompt)
python --version

# Install dependencies
pip install -r requirements.txt

# Run tests to verify setup
pytest
```

## Repository Structure

```
learningpython/
├── docs/
│   └── chapters/          # Tutorial markdown files
├── src/                   # Source code examples
├── tests/                 # Test files
├── scripts/               # Utility scripts
└── requirements.txt      # Python dependencies
```

---

*Happy Learning!*