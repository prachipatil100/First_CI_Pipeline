
import importlib

module = importlib.import_module("21_largest_word")
largest_word = module.largest_word


def test_basic_sentence():
    assert largest_word("I love programming") == "programming"


def test_punctuation():
    assert largest_word("Hello, wonderful world!") == "wonderful"


def test_same_length_words():
    assert largest_word("cat dog") == "cat"


def test_empty_sentence():
    assert largest_word("") == ""


def test_single_word():
    assert largest_word("Python") == "Python"
