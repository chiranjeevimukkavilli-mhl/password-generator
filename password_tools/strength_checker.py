from datetime import date

from zxcvbn import zxcvbn

from password_tools.indian_names import find_indian_names
from password_tools.password_error import PasswordError
from password_tools.password_strength import GOOD_ENOUGH_SCORE, PasswordStrength
from password_tools.personal_details import PersonalDetails, letters_and_digits

# zxcvbn refuses longer passwords, because checking them would take too long.
MAX_CHECKED_LENGTH = 72

EMPTY_MESSAGE = "Enter a password to check."
TOO_LONG_MESSAGE = (
    f"Only passwords of up to {MAX_CHECKED_LENGTH} characters can be checked. "
    "Enter a shorter one."
)
NAME_WARNING = "Common names and surnames are easy to guess."
PERSONAL_TIP = (
    "Do not use names, numbers or dates from your life, "
    "or from people close to you."
)


def check_strength(
    password: str, details: PersonalDetails = PersonalDetails()
) -> PasswordStrength:
    """Rate how hard the password is to guess, with a warning and tips if it is weak.

    A password that contains a personal detail is never good enough.
    """
    if not password:
        raise PasswordError(EMPTY_MESSAGE)
    if len(password) > MAX_CHECKED_LENGTH:
        raise PasswordError(TOO_LONG_MESSAGE)

    names = find_indian_names(password)
    # zxcvbn also finds the entered words with swapped characters, such as "Pr1y@".
    result = zxcvbn(password, user_inputs=[*details.words, *names])
    result_without_names = zxcvbn(password, user_inputs=list(details.words))
    score = result["score"]
    # A name can also be a common password, such as "summer". That warning says more.
    warning = result_without_names["feedback"]["warning"]
    tips = tuple(result["feedback"]["suggestions"])

    # zxcvbn gives no warning about words it was given.
    has_name = any(match.get("matched_word") in names for match in result["sequence"])
    if has_name and score < GOOD_ENOUGH_SCORE and not warning:
        warning = NAME_WARNING

    found = _personal_details_in(password, details)
    if found:
        score = min(score, GOOD_ENOUGH_SCORE - 1)
        warning = f"It contains {' and '.join(found)} you entered."
        tips = (PERSONAL_TIP, *tips)
    return PasswordStrength(score, warning, tips)


def _personal_details_in(password: str, details: PersonalDetails) -> list[str]:
    """Return the kinds of detail in the password, as words for the warning."""
    plain_password = letters_and_digits(password)
    found = []
    if any(word in plain_password for word in details.words):
        found.append("a word")
    date_forms = [form for day in details.dates for form in _date_forms(day)]
    if any(form in plain_password for form in date_forms):
        found.append("a date")
    return found


def _date_forms(day: date) -> tuple[str, ...]:
    """Return the shortest common forms. Longer ones, like 14031994, contain these."""
    return (f"{day:%d%m}", f"{day:%m%d}", f"{day:%Y}")
