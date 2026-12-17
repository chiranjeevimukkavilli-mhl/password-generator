# Architecture: how the app works today

Describes the code as it is, and is updated when the code changes. The plan is in
[PRD.md](../PRD.md), the reasons in [DECISIONS.md](../DECISIONS.md).

## Today

`app.py` is the page, with one tab to generate a password and one to check a password. It
reads the form, calls `password_tools/` and shows the result, or the message of a
`PasswordError`. The page keeps no password: the next action on it clears the result. What the
user typed stays in its box, in the memory of that browser session, until the page is closed.

`.streamlit/config.toml` turns off Streamlit's usage statistics.

| File in `password_tools/` | Holds |
| --- | --- |
| `password_options.py` | `PasswordOptions`: the length, the chosen types and the allowed symbols |
| `password_generator.py` | `generate_password(options)` and the length limits |
| `strength_checker.py` | `check_strength(password)`, the only file that uses `zxcvbn` |
| `password_strength.py` | `PasswordStrength`: score, label, warning, tips and whether it is good enough |
| `personal_details.py` | `PersonalDetails`: the words and dates the user entered |
| `personal_details_parser.py` | `parse_personal_details(words, dates)`: reads the two boxes |
| `password_error.py` | `PasswordError`: input the user can correct |

How a password is made:

1. Refuse a length outside 8 to 64, or no chosen type. When symbols are chosen, also refuse an
   empty list of allowed symbols, or one with anything but keyboard symbols
   (`string.punctuation`). A symbol typed twice counts once.
2. Pick one character of every chosen type, so none is missing.
3. Fill up to the length from all chosen types together.
4. Shuffle, so the types do not always come in the same order.

All random choices come from `secrets`.

How a password is checked: refuse an empty one or one over 72 characters, then let `zxcvbn`
score it from 0 to 4. A score of 3 or more is good enough.

How personal details are used: the password is put in lowercase without punctuation. If it then
contains an entered word, or an entered date as day and month, month and day, or year, the score
is at most 2. `zxcvbn` also gets the words, so it finds them with swapped characters.

## Findings

Tried on 2026-12-17 with Python 3.12.

- `zxcvbn` 4.5.0 scores from 0 to 4. `Password123!` scores 1 and a random 16-character
  password scores 4.
- `zxcvbn` raises `IndexError` for an empty password and `ValueError` above 72 characters.
- Streamlit 1.68.0 includes `streamlit.testing.v1.AppTest`, which can test the page without a
  browser.

## Not verified

- The page was tried in Edge on Windows only.
- It has not been run on a server.
