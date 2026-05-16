import os
import sys

# Ensure project's src/ directory is on sys.path so tests can import the package
# when running the test file directly (python tests/test_add.py).
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)
