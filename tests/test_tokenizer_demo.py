from learningpython import tokenizer_demo as td


def test_char_tokens():
    assert td.char_tokens("ab") == [("CHAR", "a"), ("CHAR", "b")]


def test_word_tokens():
    assert td.word_tokens("hello world") == [("WORD", "hello"), ("WORD", "world")]
    assert td.word_tokens("") == []


def test_simple_tokens_numbers_and_ident():
    tokens = td.simple_tokens("x = 42 + y")
    # Expect IDENT 'x', WHITESPACE ' ', PUNCT '=', WHITESPACE ' ', NUMBER '42', ...
    types = [t[0] for t in tokens]
    assert "IDENT" in types
    assert "NUMBER" in types


def test_explain_tokenization_empty():
    out = td.explain_tokenization("")
    assert "Input: ''" in out
    assert "(none)" in out
