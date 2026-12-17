"""Use case 4: read the personal details the user enters."""

from datetime import date

import pytest

from password_tools.password_error import PasswordError
from password_tools.personal_details import PersonalDetails
from password_tools.personal_details_parser import parse_personal_details


def test_words_are_separated_by_commas_or_spaces():
    details = parse_personal_details("priya sharma, bruno", "")

    assert details.words == ("priya", "sharma", "bruno")


def test_capitals_and_punctuation_in_words_do_not_matter():
    assert parse_personal_details("O'Brien", "").words == ("obrien",)


def test_dates_are_read_with_the_day_first():
    assert parse_personal_details("", "02/11/2019").dates == (date(2019, 11, 2),)


def test_several_dates_can_be_entered():
    details = parse_personal_details("", "14/03/1994, 02/11/2019")

    assert details.dates == (date(1994, 3, 14), date(2019, 11, 2))


@pytest.mark.parametrize("empty", ["", "  ", " , "])
def test_empty_boxes_give_no_details(empty):
    assert parse_personal_details(empty, empty) == PersonalDetails()


@pytest.mark.parametrize("words", ["Li", "Priya, Li", "a-b"])
def test_word_under_3_letters_or_digits_is_refused(words):
    with pytest.raises(PasswordError, match="at least 3 letters or digits"):
        parse_personal_details(words, "")


@pytest.mark.parametrize("dates", ["31/02/1994", "1994-03-14", "14/03/94", "soon"])
def test_date_that_does_not_exist_or_is_written_differently_is_refused(dates):
    with pytest.raises(PasswordError, match="DD/MM/YYYY"):
        parse_personal_details("", dates)


def test_error_does_not_contain_the_detail():
    with pytest.raises(PasswordError) as error:
        parse_personal_details("", "31/02/1994")

    assert "31/02/1994" not in str(error.value)
