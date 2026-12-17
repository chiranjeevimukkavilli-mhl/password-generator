import secrets
import string

from password_tools.password_error import PasswordError
from password_tools.password_options import PasswordOptions

MIN_LENGTH = 8
MAX_LENGTH = 64

LENGTH_MESSAGE = f"Choose a length from {MIN_LENGTH} to {MAX_LENGTH}."
NO_TYPE_MESSAGE = "Choose at least one character type."
NO_SYMBOLS_MESSAGE = "Enter the symbols the site allows, or do not choose symbols."
WRONG_SYMBOLS_MESSAGE = (
    "Allowed symbols can only be keyboard symbols such as !@#. "
    "Remove letters, digits, spaces and non-English characters."
)


def generate_password(options: PasswordOptions) -> str:
    """Return a random password with at least one character of every chosen type."""
    if not MIN_LENGTH <= options.length <= MAX_LENGTH:
        raise PasswordError(LENGTH_MESSAGE)
    if options.has_symbols:
        _check_allowed_symbols(options.allowed_symbols)
    chosen_types = _chosen_types(options)
    if not chosen_types:
        raise PasswordError(NO_TYPE_MESSAGE)

    one_of_each = [secrets.choice(characters) for characters in chosen_types]
    all_characters = "".join(chosen_types)
    the_rest = [
        secrets.choice(all_characters)
        for _ in range(options.length - len(one_of_each))
    ]

    password = one_of_each + the_rest
    # Without this, the first characters would always follow the order of the types.
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def _check_allowed_symbols(allowed_symbols: str) -> None:
    if not allowed_symbols:
        raise PasswordError(NO_SYMBOLS_MESSAGE)
    if not set(allowed_symbols) <= set(string.punctuation):
        raise PasswordError(WRONG_SYMBOLS_MESSAGE)


def _chosen_types(options: PasswordOptions) -> list[str]:
    """Return the characters of each chosen type, one string per type."""
    # A symbol typed twice must not be picked twice as often.
    unique_symbols = "".join(dict.fromkeys(options.allowed_symbols))
    types = [
        (options.has_uppercase, string.ascii_uppercase),
        (options.has_lowercase, string.ascii_lowercase),
        (options.has_digits, string.digits),
        (options.has_symbols, unique_symbols),
    ]
    return [characters for is_chosen, characters in types if is_chosen]
