"""Tiny tokenizer demo.

Provides simple tokenization utilities and a CLI to display how a string is tokenized.

Functions:
- char_tokens(text): list of single-character tokens
- word_tokens(text): simple whitespace-based word tokens
- simple_tokens(text): a small regex-based tokenizer producing IDENT, NUMBER, PUNCT, WHITESPACE

This module is intentionally small and educational.
"""
from __future__ import annotations

import re
from typing import List, Tuple

# Token type is a tuple of (type, value)
Token = Tuple[str, str]


def char_tokens(text: str) -> List[Token]:
    """Return a list of character tokens.

    Each token is ("CHAR", character).
    """
    return [("CHAR", ch) for ch in text]


def word_tokens(text: str) -> List[Token]:
    """Return a list of word tokens split on whitespace.

    Each token is ("WORD", word).
    """
    if not text:
        return []
    return [("WORD", w) for w in text.split()]


# A very small tokenizer regex: numbers, identifiers (letters+_), punctuation, whitespace
_TOKEN_RE = re.compile(r"(?P<NUMBER>\d+(?:\.\d+)?)|(?P<IDENT>[A-Za-z_][A-Za-z0-9_]*)|(?P<WHITESPACE>\s+)|(?P<PUNCT>.)")


def simple_tokens(text: str) -> List[Token]:
    """Tokenize the input into NUMBER, IDENT, WHITESPACE, and PUNCT tokens.

    Returns a list of (type, value) tuples in the order they appear.
    """
    tokens: List[Token] = []
    for m in _TOKEN_RE.finditer(text):
        kind = m.lastgroup
        value = m.group(0)
        tokens.append((kind, value))
    return tokens


def explain_tokenization(text: str) -> str:
    """Return a human-readable explanation of tokenization steps for the text."""
    lines = []
    lines.append(f"Input: {text!r}")

    lines.append("\nCharacter tokens:")
    chars = char_tokens(text)
    lines.append(" ".join(f"{t[1]!r}" for t in chars) if chars else "(none)")

    lines.append("\nWord tokens (split on whitespace):")
    words = word_tokens(text)
    lines.append(" ".join(f"{t[1]!r}" for t in words) if words else "(none)")

    lines.append("\nSimple regex tokens (type, value):")
    simple = simple_tokens(text)
    if simple:
        for t in simple:
            lines.append(f"  {t[0]:10s} {t[1]!r}")
    else:
        lines.append("  (none)")

    return "\n".join(lines)


def _demo():
    import argparse

    p = argparse.ArgumentParser(description="Tiny tokenizer demo: show tokenization steps for a string")
    p.add_argument("text", nargs="?", default="Hello, world! 42", help="Text to tokenize")
    args = p.parse_args()
    print(explain_tokenization(args.text))


if __name__ == "__main__":
    _demo()
