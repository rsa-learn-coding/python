import os
import sys

# When running this test file directly (python tests/test_add.py), ensure the
# project's `src/` directory is on sys.path so the `learningpython` package can
# be imported. When running under pytest this is unnecessary but harmless.
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from learningpython import add


def test_add_positive():
    assert add(2, 3) == 5


def test_add_negative():
    assert add(-1, -1) == -2
