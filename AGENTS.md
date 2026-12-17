# Instructions for coding agents

A small Streamlit app that generates passwords and rates their strength.

## Read first

| File | Holds |
| --- | --- |
| [CONSTITUTION.md](CONSTITUTION.md) | Principles that always win |
| [coding-standards.md](coding-standards.md) | The rules for code, tests and commits |
| [PRD.md](PRD.md) | What to build, the use cases and what is out of scope |
| [DECISIONS.md](DECISIONS.md) | Choices already made, and open ones |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | How the app works today, and what was tried |
| [docs/ISSUES.md](docs/ISSUES.md) | Known problems and improvement ideas |

Local working notes, not part of this repository, are in `.agent_helper_docs/`. If the folder
exists, read `STATE.md` (current task) and `PLAN.md` (steps) first, and update them before
handing work back. Improvements the user finds while reading the code go into
`docs/REVIEW_IMPROVEMENTS.md` in that folder.

## Stack

Python 3.12, uv, Streamlit, `zxcvbn` (strength), pytest.

## Layout

| Path | Holds |
| --- | --- |
| `app.py` | The page |
| `password_tools/` | Generating and rating passwords, without Streamlit |
| `tests/` | One test file per module, and one for the page |

## Commands

| Task | Command |
| --- | --- |
| Install | `uv sync` |
| Run the app | `uv run streamlit run app.py` |
| Run the tests | `uv run pytest` |

## How to work

- Build only what the PRD describes. If something is unclear, ask instead of guessing.
- Offer options for a real choice and let the user decide; then record it in `DECISIONS.md`.
- Work on one use case at a time and stop for the user's review after each.
- Before handing code back, review it with the `review-code` skill
  (`.claude/skills/review-code/SKILL.md`), and update `docs/ARCHITECTURE.md` if the way the
  app works changed.
- Commit and push only when asked.
- Report test results as they are, including failures and checks that were not run.
