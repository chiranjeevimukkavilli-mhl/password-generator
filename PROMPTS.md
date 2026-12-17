# Prompts

## A weak prompt and its improved version

**Weak**, my first message about this app:

> I was thinking of a password generator which copies to clipboard. What do you say? or is it too
> generic?

**What went wrong:** it names an idea, but not the language, what the page looks like or what is
out of scope. The AI filled the gaps itself. It planned a TypeScript page, then a FastAPI app, and
was about to write the documents before I had seen what the page would look like. I needed three
more messages to get to Python, uv and Streamlit.

**Improved**, what I would send now:

> Plan a small password generator as a web page, with Python, uv and Streamlit.
>
> Use cases: generate a password from a length and character types, use only the symbols a site
> allows, and check how strong a password is. Give each one an error flow.
>
> Out of scope: saving passwords and user accounts.
>
> First show me a sketch of the page and 2 or 3 options for checking strength, with one catch
> each. Do not write files or code until I have chosen.

**Why it is better:** it fixes the choices I have already made, says what not to build, asks for
options where I have not decided, and tells the AI when to stop and wait.

## A mistake the AI made, and how I caught it

**The mistake:** I asked whether passwords should be checked against a library of names. The AI
said that `zxcvbn`, the strength library we use, already does this. It had tried 30 names and
found 27 of them in the library's word lists.

**How I caught it:** I tried the app with my own first name followed by `@123`. The page said it
was good enough. Anyone who knows me could guess it.

**Why it happened:** the AI checked whether the names were in the lists, not whether a password
made from them was refused. Two things were hidden by that:

- My name is in a list of words from Wikipedia, as a rare word, so it counts as hard to guess.
- A second test with 49 common Indian names found 19 in no list at all, such as Lavanya and Ravi.
  Most names in the lists are from the United States.

**What I learned:** test the result the user sees, with my own examples, not only the step the AI
says it checked.

**The fix:** we compared four sources of names, and the app now knows about 40,800 Indian names.
My name followed by `@123` is refused. The comparison is in [DECISIONS.md](DECISIONS.md), entry 7,
and what is still missed is in [docs/ISSUES.md](docs/ISSUES.md), I-04.
