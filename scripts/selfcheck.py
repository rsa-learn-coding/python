"""Run quick self-checks for tokenizer_demo when pytest isn't available.
"""
from learningpython import tokenizer_demo as td


def main():
    # Basic assertions
    assert td.char_tokens('ab') == [('CHAR', 'a'), ('CHAR', 'b')]
    assert td.word_tokens('hello world') == [('WORD', 'hello'), ('WORD', 'world')]
    assert td.word_tokens('') == []

    print('simple tokens for "x = 42 + y":')
    for t in td.simple_tokens('x = 42 + y'):
        print(' ', t)

    print('\nexplain_tokenization for "Hello, 123":')
    print(td.explain_tokenization('Hello, 123'))

    print('\nAll self-checks passed')


if __name__ == '__main__':
    main()
