from functools import cache
from pathlib import Path

from faker.providers.person.en_IN import Provider as FakerIndianNames

# Shorter names hide in too many good passwords.
MIN_NAME_LENGTH = 4
# First names with at least 1,000 records in Indian voter lists, from
# https://doi.org/10.7910/DVN/WZGJBM (CC0). See DECISIONS.md, entry 7.
VOTER_LIST_FILE = Path(__file__).with_name("voter_list_names.txt")


def find_indian_names(password: str) -> list[str]:
    """Return the common Indian names inside the password, in lowercase."""
    known_names = _known_names()
    text = password.lower()
    parts = (
        text[start:end]
        for start in range(len(text))
        for end in range(start + MIN_NAME_LENGTH, len(text) + 1)
    )
    return [part for part in parts if part in known_names]


# The names are read once, not for every password.
@cache
def _known_names() -> frozenset[str]:
    voter_list_names = VOTER_LIST_FILE.read_text(encoding="ascii").split()
    # The voter lists have few surnames.
    faker_names = (*FakerIndianNames.first_names, *FakerIndianNames.last_names)
    return frozenset([*voter_list_names, *(name.lower() for name in faker_names)])
