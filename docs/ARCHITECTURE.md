# Architecture: how the app works today

Describes the code as it is, and is updated when the code changes. The plan is in
[PRD.md](../PRD.md), the reasons in [DECISIONS.md](../DECISIONS.md).

## Today

No code yet.

## Findings

Tried on 2026-12-17 with Python 3.12.

- `zxcvbn` 4.5.0 scores from 0 to 4. `Password123!` scores 1 and a random 16-character
  password scores 4.
- `zxcvbn` raises `IndexError` for an empty password and `ValueError` above 72 characters.
- Streamlit 1.68.0 includes `streamlit.testing.v1.AppTest`, which can test the page without a
  browser.

## Not verified

Nothing has been run beyond the findings above.
