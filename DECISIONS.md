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

## 4. When a password is good enough (2026-12-17)

`zxcvbn` scores from 0 to 4 by the number of guesses a password needs.

| Option | For | Against |
| --- | --- | --- |
| Score 3 or more (over about 100 million guesses) | `zxcvbn` itself calls 3 "safely unguessable" | Less margin than 4 |
| Score 4 only (over about 10 billion guesses) | Stricter | In our samples a generated password needed 12 characters instead of 10 |

**Chosen: 3 or more, as the AI recommended.** `Summer2026!` scores 2 and is refused; a generated
password of 10 characters scores 3 and passes. A generated password of 8 characters scores 2,
so it shows "Not good enough", which is right.

## 5. How to copy a password (2026-12-17)

| Option | For | Against |
| --- | --- | --- |
| Plain text, selected by hand | Nothing to build | Awkward; `l`, `I` and `1` look alike |
| Streamlit's code box | Built-in copy button and a clearer font | The app cannot tell whether copying worked, or clear the clipboard later |
| Our own button | Could show an error and clear the clipboard | Needs JavaScript |

**Chosen: the code box, as the AI recommended.** It is one line of Python, and the password can
still be selected by hand if the button fails.

## 6. How to find personal details in a password (2026-12-17)

My idea: a password made from names and birthdays is easy to guess for anyone who knows the
person. We tried the options with a made-up person, Priya Sharma, born 14/03/1994.

| Option | `Sharma14031994` | `PriyaSharma1994` |
| --- | --- | --- |
| Only `zxcvbn`, with the details given to it | Refused | Accepted |
| Django's similarity validator | Refused | Accepted, and it needs a whole web framework |
| Our own rule: does the password contain a detail? | Refused | Refused |

**Chosen: our own rule, on top of `zxcvbn`, as the AI recommended.** `zxcvbn` still gets the
words, because it spots swaps such as `Pr1y@Sh@rma`, which our rule does not.

We also considered refusing every name in a library of names. `zxcvbn` already knows about
14,700 names, and short names hide in normal words ("Ann" in "channel"), so good passwords
would be refused. Only what the user enters is refused.
*Superseded in part on 2026-12-17 by entry 7: known Indian names now lower the score, but a
name alone still does not refuse a password.*

The first principle in the constitution now covers personal details too.

## 7. Where to get Indian names (2026-12-17)

`Lavanya@123` scored 3 and passed, because `zxcvbn` knows few Indian names. We tried four
sources with 199 common Indian names (134 first names, 65 surnames), each as `Name@123`.
Without a list, 56 of them are refused.

| Option | Refused, of 199 | Names | Memory | Licence | Origin |
| --- | --- | --- | --- | --- | --- |
| A. `names-dataset` | 197 | 1.7 million | 1.8 GB | MIT or Apache-2.0, its pages differ | Leaked Facebook accounts |
| B. `global-gender-predictor` | 199 | 4.1 million | 366 MB or more, 7 s to load | MIT, data CC0 | World Gender Name Dictionary of WIPO, many sources |
| C. Voter list names and Faker's Indian names | 189 | 41,000 | Under 35 MB | CC0 and MIT | Indian voter lists; Faker's own list |
| D. `indian-names` | 154 | 1,500 | Under 1 MB | BSD-3 | Websites it does not name |

**Chosen: C, as the AI recommended.** I first leaned towards B because it found every name, but
it needs at least ten times the memory for ten more names. A was out of the question: its data
was leaked.

The voter list names come from the [data behind `naampy`](https://doi.org/10.7910/DVN/WZGJBM):
first names with at least 1,000 records each, and nothing about a single person. We keep them as
a file, because the `naampy` library itself needs PyTorch. The voter list has few surnames, so
Faker adds them.

The names found in a password are given to `zxcvbn`, which lowers the score. The password is not
simply refused, so a long random one with a name inside can still be good enough. In our samples
no random password and no passphrase of three or four words was refused because of this list.

Known limit: ten of the 199 still pass, such as `Ananya@123` and `Gowda@123`. The personal
details boxes find those when the user enters them.
