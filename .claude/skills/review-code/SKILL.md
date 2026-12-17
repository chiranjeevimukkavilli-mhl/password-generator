---
name: review-code
description: Review a code change in this project for bugs, broken principles and coding standards. Use after writing or changing code, before every commit, or when asked for a code review.
---

# Review code

1. Read `CONSTITUTION.md`, `coding-standards.md` and the use case in `PRD.md` that the change
   belongs to.
2. Look only at the change: `git diff`, `git diff --staged` and new files. Read enough of the
   code around it to judge it.
3. Check, in this order:
   - **Principles:** is a password saved, logged or put in an error message? Is `random` used
     instead of `secrets`?
   - **Correctness:** does it do what the use case says, including the error flow? Try the
     limits: shortest, longest, empty.
   - **Tests:** was the test there before the code? Would it fail if the code were wrong?
   - **Standards:** go through `coding-standards.md`.
4. Run `uv run pytest` and report the real result.
5. Report only real findings, the most important first. For each one give `file:line`, the
   principle or rule number, why it matters here, and the fix. If nothing needs changing, say
   so.
6. Change code only when the user asks for it.
