from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class PersonalDetails:
    """What the user entered about themselves and people close to them.

    Words hold only lowercase letters and digits, see `letters_and_digits`.
    """

    words: tuple[str, ...] = ()
    dates: tuple[date, ...] = ()


def letters_and_digits(text: str) -> str:
    """Return the text in lowercase without punctuation, so "Pri.ya" equals "priya"."""
    return "".join(character for character in text.casefold() if character.isalnum())
