# Constitution

Principles that do not change from task to task. If a request, a rule or a piece of code
conflicts with one of these, the principle wins. Changing one needs its own commit and an
entry in [DECISIONS.md](DECISIONS.md).

1. **Passwords and personal details are never kept.** No password, generated or typed, and no
   personal detail the user enters is written to a file, a database, a log, an error message or
   a URL, or sent to another service.
2. **Randomness is secure.** Passwords come only from Python's `secrets` module, never from
   `random`.
3. **Tests come first.** A behaviour starts as a failing test. The test is committed before
   the code that makes it pass.
4. **Errors are honest.** When something cannot be done, the user is told what is wrong and
   how to fix it. The app never quietly changes what the user asked for.
5. **Every line is understood.** Code that its author cannot explain is not committed,
   whoever or whatever wrote it.
6. **Small wins.** The simplest thing that meets the PRD is the right one. New features go
   into the PRD before they go into the code.
