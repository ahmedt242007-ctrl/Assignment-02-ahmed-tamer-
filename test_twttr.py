from twttr import shorten


def test_lowercase():
    assert shorten("hello") == "hll"
    assert shorten("education") == "dctn"


def test_uppercase():
    assert shorten("HELLO") == "HLL"
    assert shorten("EDUCATION") == "DCTN"


def test_mixed_case():
    assert shorten("HeLLo WoRLd") == "HLL WRLd"


def test_numbers():
    assert shorten("CS50") == "CS50"
    assert shorten("Hello123") == "Hll123"


def test_punctuation():
    assert shorten("Hello, World!") == "Hll, Wrld!"


def test_no_vowels():
    assert shorten("rhythm") == "rhythm"


def test_all_vowels():
    assert shorten("aeiouAEIOU") == ""


def test_empty_string():
    assert shorten("") == ""
