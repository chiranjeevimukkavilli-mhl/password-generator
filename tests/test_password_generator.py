"""Use case 1: generate a password from a length and the chosen character types.
Use case 2: use only the symbols a site allows.
"""

import string

import pytest

from password_tools.password_error import PasswordError
from password_tools.password_generator import generate_password
from password_tools.password_options import PasswordOptions

SYMBOLS = "!@#$%^&*"

# Passwords are random, so a rule that must always hold is checked on many of them.
MANY = 200


def options(
    length=16,
    uppercase=False,
    lowercase=False,
    digits=False,
    symbols=False,
    allowed_symbols=SYMBOLS,
):
    """Options with every type off, so each test names only the types it needs."""
    return PasswordOptions(
        length=length,
        has_uppercase=uppercase,
        has_lowercase=lowercase,
        has_digits=digits,
        has_symbols=symbols,
        allowed_symbols=allowed_symbols,
    )


def all_types(length=16):
    return options(length, uppercase=True, lowercase=True, digits=True, symbols=True)


@pytest.mark.parametrize("length", [8, 16, 64])
def test_password_has_the_chosen_length(length):
    assert len(generate_password(all_types(length))) == length


@pytest.mark.parametrize(
    ("chosen_type", "allowed"),
    [
        ("uppercase", string.ascii_uppercase),
        ("lowercase", string.ascii_lowercase),
        ("digits", string.digits),
        ("symbols", SYMBOLS),
    ],
)
def test_password_uses_only_the_chosen_type(chosen_type, allowed):
    password = generate_password(options(length=64, **{chosen_type: True}))

    assert set(password) <= set(allowed)


def test_password_has_every_chosen_type_even_at_the_shortest_length():
    for _ in range(MANY):
        characters = set(generate_password(all_types(length=8)))

        assert characters & set(string.ascii_uppercase)
        assert characters & set(string.ascii_lowercase)
        assert characters & set(string.digits)
        assert characters & set(SYMBOLS)


def test_password_does_not_always_start_with_the_same_type():
    first_characters = {generate_password(all_types())[0] for _ in range(MANY)}

    assert first_characters & set(string.ascii_uppercase)
    assert first_characters & set(string.ascii_lowercase)


def test_two_passwords_are_different():
    assert generate_password(all_types()) != generate_password(all_types())


def test_no_chosen_type_is_refused():
    with pytest.raises(PasswordError, match="Choose at least one character type."):
        generate_password(options())


@pytest.mark.parametrize("length", [7, 65])
def test_length_outside_the_limits_is_refused(length):
    with pytest.raises(PasswordError, match="Choose a length from 8 to 64."):
        generate_password(all_types(length))


def test_password_uses_only_the_symbols_the_site_allows():
    chosen = options(lowercase=True, symbols=True, allowed_symbols="!@#")

    for _ in range(MANY):
        symbols = set(generate_password(chosen)) - set(string.ascii_lowercase)

        assert symbols
        assert symbols <= set("!@#")


def test_every_keyboard_symbol_can_be_allowed():
    password = generate_password(
        options(symbols=True, allowed_symbols=string.punctuation)
    )

    assert set(password) <= set(string.punctuation)


def test_symbol_typed_many_times_counts_once():
    password = generate_password(
        options(length=64, symbols=True, allowed_symbols="!" * 50 + "@")
    )

    # Counted once each, about 32 of the 64 are "@". Counted 50 to 1, about 1 would be.
    assert password.count("@") > 10


@pytest.mark.parametrize("allowed_symbols", ["", "abc"])
def test_allowed_symbols_do_not_matter_when_symbols_are_not_chosen(allowed_symbols):
    password = generate_password(options(digits=True, allowed_symbols=allowed_symbols))

    assert set(password) <= set(string.digits)


def test_empty_allowed_symbols_are_refused():
    with pytest.raises(PasswordError, match="Enter the symbols the site allows"):
        generate_password(options(symbols=True, allowed_symbols=""))


@pytest.mark.parametrize(
    "allowed_symbols",
    ["!a", "!1", "! ", "!\u00e9"],
    ids=["letter", "digit", "space", "non-English"],
)
def test_allowed_symbols_with_anything_else_are_refused(allowed_symbols):
    with pytest.raises(PasswordError, match="can only be keyboard symbols"):
        generate_password(options(symbols=True, allowed_symbols=allowed_symbols))
