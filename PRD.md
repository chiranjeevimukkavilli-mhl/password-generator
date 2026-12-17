# Password Generator: product requirements

## Problem

People reuse passwords or make up weak ones because inventing a good one is tedious.
Generated passwords are often rejected too, because a website allows only certain symbols.
And many people cannot tell whether a password is weak: `Password123!` has four kinds of
characters and is still easy to guess.

## Users

- Anyone signing up for a website who needs a strong password it will accept.
- Anyone who wants to know whether a password they already use is weak, and why.

## Features

1. **Generate a password** from a chosen length and chosen character types.
2. **Follow a site's symbol rule**: use only the symbols the site allows.
3. **Check strength**: rate a password from "Very weak" to "Very strong", say whether it is
   good enough, and give a warning and tips when it is not. Common Indian names count as easy to
   guess.
4. **Strength of generated passwords**: every generated password shows its rating.
5. **Find personal details**: refuse a password that contains a name, number or date the user
   entered about themselves or people close to them.

## Use cases

### 1. Generate a password

1. The user chooses a length from 8 to 64 (16 at the start).
2. The user ticks one or more types: uppercase, lowercase, digits, symbols.
3. The user selects "Generate".
4. The page shows a password of that length, with at least one character of every ticked
   type, its strength and a button to copy it.

**Error flow:** no type is ticked. No password is made; the page says "Choose at least one
character type."

### 2. Use only the symbols a site allows

1. The user ticks "Symbols" and edits the allowed symbols, for example to `!@#`.
2. The user selects "Generate".
3. Every symbol in the password is one of the allowed ones. A symbol typed twice counts once.

**Error flow:** the allowed symbols are empty, or contain a letter, digit, space or
non-English character. No password is made; the page says what is wrong with the list.

### 3. Check a password's strength

1. The user opens "Check strength", types a password and selects "Check".
2. The page shows the rating and "Good enough" (a score of 3 or 4 out of 4) or "Not good
   enough" (0 to 2), and a warning and tips when there are any.
3. A common Indian name of at least 4 letters makes the password easier to guess, so
   `Lavanya@123` is "Not good enough". Capitals do not matter. A long random
   password that happens to contain a name can still be good enough.
4. The page also says that a strong password is still unsafe if it was leaked or is used on
   more than one site.

**Error flow:** the password is empty or longer than 72 characters. No rating is shown; the
page says which limit was broken.

### 4. Check a password against personal details

1. On "Check strength", the user can fill in two optional boxes: words and numbers about them
   (names, city, phone number) and dates that matter to them (birthdays, a wedding). Several
   are separated by commas or spaces. They can belong to other people too.
2. The user types a password and selects "Check".
3. If the password contains one of them, the page shows "Not good enough", however long the
   password is, and says whether it was a word or a date. Capitals and punctuation do not
   matter. A date is found as day and month, month and day, or year.

**Error flow:** a word has fewer than 3 letters or digits, or a date does not exist or is not
written as DD/MM/YYYY. No rating is shown; the page says what to correct.

## Out of scope

- Saving passwords. That needs a master password, encryption and recovery, which is a
  different and much larger product.
- User accounts.
- Checking whether a password appeared in a data leak.
- Clearing the clipboard after copying, see [DECISIONS.md](DECISIONS.md), entry 5.

## Done when

- The four use cases and their error flows work on the page.
- At least 20 tests pass, locally and on every pull request.
