"""The page: the four use cases and their error flows, as a user sees them."""

import string
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

APP_FILE = Path(__file__).parent.parent / "app.py"


@pytest.fixture
def page():
    return AppTest.from_file(str(APP_FILE), default_timeout=30).run()


def click(page, label):
    button = next(button for button in page.button if button.label == label)
    button.click().run()


def check(page, password):
    page.text_input(key="password_to_check").input(password)
    click(page, "Check")


def test_page_opens_without_a_password_or_an_error(page):
    assert not page.exception
    assert not page.code
    assert not page.error


def test_generate_shows_a_password_of_16_characters_to_copy(page):
    click(page, "Generate")

    assert len(page.code[0].value) == 16


def test_generate_uses_the_chosen_length(page):
    page.slider(key="length").set_value(20)
    click(page, "Generate")

    assert len(page.code[0].value) == 20


def test_generate_uses_the_chosen_type_and_allowed_symbols(page):
    for unticked in ("uppercase", "lowercase"):
        page.checkbox(key=unticked).uncheck()
    page.text_input(key="allowed_symbols").input("!@#")
    click(page, "Generate")

    assert set(page.code[0].value) <= set(string.digits + "!@#")


def test_generated_password_shows_its_strength(page):
    click(page, "Generate")

    assert page.success[0].value == "Very strong: good enough"


def test_generate_without_a_type_shows_an_error_and_no_password(page):
    for checkbox in page.checkbox:
        checkbox.uncheck()
    click(page, "Generate")

    assert page.error[0].value == "Choose at least one character type."
    assert not page.code


def test_generate_without_allowed_symbols_shows_an_error_and_no_password(page):
    page.text_input(key="allowed_symbols").input("")
    click(page, "Generate")

    assert "Enter the symbols the site allows" in page.error[0].value
    assert not page.code


def test_weak_password_is_not_good_enough_and_gets_tips(page):
    check(page, "Password123!")

    assert page.warning[0].value == "Weak: not good enough"
    shown = " ".join(markdown.value for markdown in page.markdown)
    assert "This is similar to a commonly used password." in shown
    assert "Add another word or two." in shown


def test_strong_password_is_good_enough(page):
    check(page, "k7#Rm!x2Qp@9vTz$")

    assert page.success[0].value == "Very strong: good enough"


def test_strength_comes_with_a_note_about_leaked_and_reused_passwords(page):
    check(page, "k7#Rm!x2Qp@9vTz$")

    assert "leaked" in page.caption[0].value


@pytest.mark.parametrize(
    ("password", "message"),
    [("", "Enter a password to check."), ("a" * 73, "up to 72 characters")],
    ids=["empty", "too long"],
)
def test_password_that_cannot_be_checked_shows_an_error_and_no_rating(
    page, password, message
):
    check(page, password)

    assert message in page.error[0].value
    assert not page.success
    assert not page.warning


@pytest.mark.parametrize(
    ("box", "detail", "reason"),
    [
        ("personal_words", "Bruno, Priya", "It contains a word you entered."),
        ("personal_dates", "14/03/1994", "It contains a date you entered."),
    ],
)
def test_password_with_a_personal_detail_is_not_good_enough(page, box, detail, reason):
    page.text_input(key=box).input(detail)
    check(page, "k7#Rm!Priya@1994$")

    assert "not good enough" in page.warning[0].value
    assert reason in [markdown.value for markdown in page.markdown]


@pytest.mark.parametrize(
    ("box", "detail", "message"),
    [
        ("personal_words", "Li", "at least 3 letters or digits"),
        ("personal_dates", "31/02/1994", "DD/MM/YYYY"),
    ],
)
def test_wrong_personal_detail_shows_an_error_and_no_rating(page, box, detail, message):
    page.text_input(key=box).input(detail)
    check(page, "k7#Rm!x2Qp@9vTz$")

    assert message in page.error[0].value
    assert not page.success
    assert not page.warning
