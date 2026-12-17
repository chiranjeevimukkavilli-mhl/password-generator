import re
from datetime import date, datetime

from password_tools.password_error import PasswordError
from password_tools.personal_details import PersonalDetails, letters_and_digits

# Shorter words hide in too many good passwords.
MIN_WORD_LENGTH = 3
DATE_FORMAT = "%d/%m/%Y"

SHORT_WORD_MESSAGE = (
    f"Each word or number about you needs at least {MIN_WORD_LENGTH} "
    "letters or digits. Remove the shorter ones."
)
WRONG_DATE_MESSAGE = (
    "Enter dates that exist, written as DD/MM/YYYY, such as 14/03/1994."
)


def parse_personal_details(words: str, dates: str) -> PersonalDetails:
    """Read the two boxes. Entries are separated by commas or spaces."""
    return PersonalDetails(
        words=tuple(_parse_word(entry) for entry in _entries(words)),
        dates=tuple(_parse_date(entry) for entry in _entries(dates)),
    )


def _entries(text: str) -> list[str]:
    return [entry for entry in re.split(r"[,\s]+", text) if entry]


def _parse_word(entry: str) -> str:
    word = letters_and_digits(entry)
    if len(word) < MIN_WORD_LENGTH:
        raise PasswordError(SHORT_WORD_MESSAGE)
    return word


def _parse_date(entry: str) -> date:
    try:
        return datetime.strptime(entry, DATE_FORMAT).date()
    except ValueError as error:
        raise PasswordError(WRONG_DATE_MESSAGE) from error
