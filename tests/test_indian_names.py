"""Use case 3: find common Indian names in a password."""

import pytest

from password_tools.indian_names import find_indian_names


@pytest.mark.parametrize(
    ("password", "name"),
    [
        ("Lavanya@123", "lavanya"),
        ("Kulkarni@123", "kulkarni"),
        ("LAVANYA@123", "lavanya"),
        ("k7#Rm!Lavanya@9vTz$", "lavanya"),
    ],
    ids=["first name", "surname", "capitals", "inside a longer password"],
)
def test_name_is_found(password, name):
    assert name in find_indian_names(password)


def test_name_of_4_letters_is_found():
    assert find_indian_names("Ravi@123") == ["ravi"]


def test_name_of_3_letters_is_not_found():
    assert find_indian_names("Raj@123") == []


def test_password_without_a_name_has_none():
    assert find_indian_names("k7#Rm!x2Qp@9vTz$") == []
