from dataclasses import dataclass


@dataclass(frozen=True)
class PasswordOptions:
    """What the user chose for a new password."""

    length: int
    has_uppercase: bool
    has_lowercase: bool
    has_digits: bool
    has_symbols: bool
    allowed_symbols: str
