"""Use case 3: check a password's strength.
Use case 4: check it against personal details.
"""

from datetime import date

import pytest

from password_tools.password_error import PasswordError
from password_tools.password_generator import MAX_LENGTH, generate_password
from password_tools.password_options import PasswordOptions
from password_tools.personal_details import PersonalDetails
from password_tools.strength_checker import check_strength

COMMON_PASSWORD = "Password123!"
RANDOM_PASSWORD = "k7#Rm!x2Qp@9vTz$"

# A made-up person.
DETAILS = PersonalDetails(words=("priya", "sharma"), dates=(date(1994, 3, 14),))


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


@pytest.mark.parametrize(
    "password", ["Lavanya@123", "lavanya@123", "Chiranjeevi@123", "Kulkarni@123"]
)
def test_indian_name_with_a_simple_ending_is_not_good_enough(password):
    assert not check_strength(password).is_good_enough


def test_password_that_is_weak_because_of_a_name_gets_a_warning_about_names():
    warning = check_strength("Lavanya@123").warning

    assert warning == "Common names and surnames are easy to guess."


def test_common_password_that_is_also_a_name_keeps_its_own_warning():
    assert "commonly used password" in check_strength("Summer2026!").warning


def test_random_password_with_an_indian_name_inside_is_good_enough():
    strength = check_strength("k7#Rm!Lavanya@9vTz$")

    assert strength.is_good_enough
    assert strength.warning == ""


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


@pytest.mark.parametrize(
    "password",
    ["k7#Rm!Priya@9vTz$", "k7#Rm!PRIYA@9vTz$", "k7#Rm!Pri.ya@9vTz$"],
    ids=["as entered", "capitals", "punctuation"],
)
def test_password_with_a_personal_word_is_not_good_enough(password):
    assert check_strength(password).is_good_enough
    assert not check_strength(password, DETAILS).is_good_enough


@pytest.mark.parametrize(
    "password",
    ["k7#Rm!1403@vTz$", "k7#Rm!0314@vTz$", "k7#Rm!1994@vTz$", "k7#Rm!14-03@vTz$"],
    ids=["day and month", "month and day", "year", "punctuation"],
)
def test_password_with_a_personal_date_is_not_good_enough(password):
    assert check_strength(password).is_good_enough
    assert not check_strength(password, DETAILS).is_good_enough


@pytest.mark.parametrize(
    ("password", "warning"),
    [
        ("k7#Rm!Priya@9vTz$", "It contains a word you entered."),
        ("k7#Rm!1994@vTz$", "It contains a date you entered."),
        ("PriyaSharma1994", "It contains a word and a date you entered."),
    ],
)
def test_warning_says_which_kind_of_detail_was_found(password, warning):
    assert check_strength(password, DETAILS).warning == warning


def test_password_with_a_personal_detail_gets_a_tip_about_it():
    tips = check_strength("PriyaSharma1994", DETAILS).tips

    assert any("names, numbers or dates" in tip for tip in tips)


def test_personal_word_with_swapped_characters_is_not_good_enough():
    assert check_strength("Pr1y@Sh@rma").is_good_enough
    assert not check_strength("Pr1y@Sh@rma", DETAILS).is_good_enough


def test_password_without_personal_details_is_still_good_enough():
    assert check_strength(RANDOM_PASSWORD, DETAILS).is_good_enough


def test_personal_detail_does_not_raise_a_low_rating():
    assert check_strength("priya", DETAILS).label == "Very weak"
