# Coding standards

The rules file: how code is written here. These are my general coding standards, cut down to
what a small Python app needs. The reasons behind them are in [CONSTITUTION.md](CONSTITUTION.md). Apply
them with judgement: when a rule makes the code worse, say so and ask.

## Design

1. Build for the PRD only. Add an abstraction when a second real use appears, not before.
2. Password logic lives in `password_tools/` and never imports Streamlit. `app.py` only reads
   the form, calls the logic and shows the result.
3. One home for each piece of knowledge, but a little duplication beats a wrong abstraction.
4. Only one module uses `zxcvbn`, so the library can be replaced in one place.
5. Pass values in as arguments; no hidden globals.

## Functions and names

6. A function does one thing, and its name says what.
7. Return or raise early instead of nesting.
8. No boolean argument that switches what a function does; write two functions.
9. Names use the PRD's words, with no abbreviations. Booleans read as statements, such as
   `has_symbols`.

## Data and errors

10. Type hints on every public function. Values that belong together are a frozen dataclass,
    not a dictionary.
11. Limits and messages are named constants.
12. Check input once, where it enters the logic, and raise `PasswordError`. `app.py` shows
    its message.
13. A message says what is wrong and how to fix it, and never contains the password or a
    personal detail.
14. Never hide an exception. Catch specific types only, and keep the cause (`raise ... from`).

## Files and comments

15. One class per file, named after the class: `password_options.py` holds
    `PasswordOptions`.
16. Import from the class's own file; `__init__.py` stays empty.
17. A comment says why, not what. Delete unused code; Git keeps it.
18. PEP 8 layout, f-strings, no wildcard imports, no `print`.

## Tests

19. Write the test, see it fail for the expected reason, then write the code.
20. One behaviour per test, named after that behaviour. Tests are fast and do not depend on
    each other.
21. Do not expect one exact random password. Test what must always be true, such as the
    length and the allowed characters.
22. Every error flow in the PRD has a test. A bug fix starts with a failing test.
23. Never weaken or delete a test just to make it pass.

## Changes

24. One purpose per commit. Refactoring and new behaviour are separate commits.
25. Each use case has its own branch and pull request, merged only when the tests pass, with
    a merge commit (not a squash) so the history shows the tests came first.
26. Before a commit, check the change against these rules and run the tests.
