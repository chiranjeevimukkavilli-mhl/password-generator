# Decisions

Options the AI suggested, what was chosen and why. A changed decision is marked
"Superseded" with a date, not deleted.

## 1. What to build (2026-12-17)

| Option | For | Against |
| --- | --- | --- |
| One-time secret link | Clear rules and error flows | Needs a database |
| Warranty tracker | Easiest | Mostly plain create, read, update, delete |
| Expense splitter | Good logic to test | Very common project |

**Chosen: none of these. A password generator, which was my own idea.** It needs no database,
so it can be finished in time and every line can be understood. A password manager was also
considered and rejected as too big, because storing passwords safely needs encryption and
recovery.

To make it more than a basic generator, it follows a site's symbol rule and rates strength.

## 2. How to build the page (2026-12-17)

| Option | For | Against |
| --- | --- | --- |
| TypeScript page with Vite | Passwords never leave the browser | Not Python |
| FastAPI with an HTML page | Familiar, has an API | Two parts to build for one small page |
| Streamlit | The whole page is Python, little code | Passwords pass through the server |

**Chosen: Streamlit, which I proposed after the AI suggested the other two.** The app has one
page and no other program calls it, so an API would add work without a use. Because passwords
pass through the server, the constitution forbids saving or logging them.

## 3. How to rate strength (2026-12-17)

| Option | For | Against |
| --- | --- | --- |
| Formula from length and character types | No library, easy to explain | Rates `Password123!` as strong |
| `zxcvbn` library | Knows common passwords, words, dates and keyboard patterns | One more dependency |

**Chosen: `zxcvbn`, as the AI recommended.** We tried it first: `Password123!` scores 1 out of
4 and a random 16-character password scores 4. It also showed two limits we must handle: it
crashes on an empty password and refuses more than 72 characters.

## Open

- **Copy to clipboard.** Streamlit can show a copy button, but it cannot tell the app whether
  copying worked, and cannot clear the clipboard later. To be discussed after the three use
  cases work.
