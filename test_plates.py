
from plates import is_valid


def test_length():
    assert is_valid("A") == False
    assert is_valid("ABCDEFG") == False
    assert is_valid("AB") == True
    assert is_valid("ABC123") == True


def test_first_two_letters():
    assert is_valid("12ABC") == False
    assert is_valid("A123") == False
    assert is_valid("AB123") == True


def test_numbers():
    assert is_valid("ABC012") == False
    assert is_valid("ABC123") == True
    assert is_valid("AB12CD") == False


def test_punctuation():
    assert is_valid("AB!123") == False
    assert is_valid("AB 123") == False
    assert is_valid("AB.123") == False
    assert is_valid("ABC123") == True
