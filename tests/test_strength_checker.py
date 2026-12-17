"""Use case 3: check a password's strength."""

import pytest

from password_tools.password_error import PasswordError
from password_tools.password_generator import MAX_LENGTH, generate_password
from password_tools.password_options import PasswordOptions
from password_tools.strength_checker import check_strength

COMMON_PASSWORD = "Password123!"
RANDOM_PASSWORD = "k7#Rm!x2Qp@9vTz$"


@pytest.mark.parametrize(
    ("password", "label"),
    [
        ("password", "Very weak"),
        ("Password123!", "Weak"),
        ("Summer2026!", "Fair"),
        ("k7#Rm!x2Qp", "Strong"),
        ("k7#Rm!x2Qp@9vTz$", "Very strong"),
    ],
)
def test_password_gets_a_label(password, label):
    assert check_strength(password).label == label


def test_fair_password_is_not_good_enough():
    assert not check_strength("Summer2026!").is_good_enough


def test_strong_password_is_good_enough():
    assert check_strength("k7#Rm!x2Qp").is_good_enough


def test_common_password_gets_a_warning():
    assert "commonly used password" in check_strength(COMMON_PASSWORD).warning


def test_weak_password_gets_tips():
    assert check_strength(COMMON_PASSWORD).tips


def test_random_password_gets_no_warning_or_tips():
    strength = check_strength(RANDOM_PASSWORD)

    assert strength.warning == ""
    assert strength.tips == ()


def test_longest_generated_password_can_be_checked():
    longest = PasswordOptions(
        length=MAX_LENGTH,
        has_uppercase=True,
        has_lowercase=True,
        has_digits=True,
        has_symbols=False,
        allowed_symbols="",
    )

    assert check_strength(generate_password(longest)).is_good_enough


def test_empty_password_is_refused():
    with pytest.raises(PasswordError, match="Enter a password to check."):
        check_strength("")


def test_password_of_72_characters_is_checked():
    assert check_strength("a" * 72).label == "Very weak"


def test_password_over_72_characters_is_refused():
    with pytest.raises(PasswordError, match="up to 72 characters"):
        check_strength("a" * 73)


def test_error_does_not_contain_the_password():
    too_long = RANDOM_PASSWORD * 5

    with pytest.raises(PasswordError) as error:
        check_strength(too_long)

    assert RANDOM_PASSWORD not in str(error.value)
