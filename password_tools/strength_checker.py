from zxcvbn import zxcvbn

from password_tools.password_error import PasswordError
from password_tools.password_strength import PasswordStrength

# zxcvbn refuses longer passwords, because checking them would take too long.
MAX_CHECKED_LENGTH = 72

EMPTY_MESSAGE = "Enter a password to check."
TOO_LONG_MESSAGE = (
    f"Only passwords of up to {MAX_CHECKED_LENGTH} characters can be checked. "
    "Enter a shorter one."
)


def check_strength(password: str) -> PasswordStrength:
    """Rate how hard the password is to guess, with a warning and tips if it is weak."""
    if not password:
        raise PasswordError(EMPTY_MESSAGE)
    if len(password) > MAX_CHECKED_LENGTH:
        raise PasswordError(TOO_LONG_MESSAGE)

    result = zxcvbn(password)
    feedback = result["feedback"]
    return PasswordStrength(
        score=result["score"],
        warning=feedback["warning"],
        tips=tuple(feedback["suggestions"]),
    )
