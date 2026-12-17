from dataclasses import dataclass

LABELS = ("Very weak", "Weak", "Fair", "Strong", "Very strong")
GOOD_ENOUGH_SCORE = 3


@dataclass(frozen=True)
class PasswordStrength:
    """How hard a password is to guess. The score goes from 0 (easy) to 4 (hard)."""

    score: int
    warning: str
    tips: tuple[str, ...]

    @property
    def label(self) -> str:
        return LABELS[self.score]

    @property
    def is_good_enough(self) -> bool:
        return self.score >= GOOD_ENOUGH_SCORE
