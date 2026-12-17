# Password Generator

A small web page that makes passwords a site will accept, and tells you whether a password you
already use is good enough.

- **Generate** a password from a length, the character types and the symbols the site allows.
- **Copy** it with one click.
- **Check strength** of any password, with a reason and tips when it is weak.
- **Find personal details**: a password with your name, phone number or birthday in it is not
  good enough.

Nothing you type or generate is saved, logged or sent to another service.

## Run it

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs the right
Python version and packages for you.

```
git clone https://github.com/chiranjeevimukkavilli-mhl/password-generator.git
cd password-generator
uv sync
uv run streamlit run app.py
```

The page opens at http://localhost:8501.

## Run the tests

```
uv run pytest
```

The same tests run on every pull request (`.github/workflows/tests.yml`).

## Blue-green deployment plan

This is a plan; the app is not deployed yet.

**Setup:** one server runs two copies of the app, blue on port 8501 and green on port 8502.
nginx stands in front and sends all visitors to one of them. Say blue is live.

1. **Deploy to green.** Install the new version there with `uv sync --locked` and start it.
   Visitors still use blue.
2. **Check green.** `http://localhost:8502/_stcore/health` must answer `ok`. Then open green
   directly, generate a password and check one.
3. **Switch.** Point nginx to port 8502 and reload it. New visitors get green.
4. **Watch.** Keep blue running for 30 minutes and look at green's error log.
5. **Finish, or go back.** If all is well, stop blue; it takes the next version. If not, point
   nginx back to port 8501 and reload. Going back needs no new installation.

**Why this is simple here:** the app has no database, so both versions can run side by side and
nothing has to be migrated.

**What to watch for:** Streamlit keeps a WebSocket connection open for each visitor, so nginx
must pass the `Upgrade` headers. When blue stops, anyone still on it is connected to green and
has to fill in the form again.

## Documents

| File | Holds |
| --- | --- |
| [PRD.md](PRD.md) | The problem, users, features and use cases |
| [CONSTITUTION.md](CONSTITUTION.md) | Principles that always win |
| [coding-standards.md](coding-standards.md) | The rules file for code, tests and commits |
| [AGENTS.md](AGENTS.md) | Instructions for coding agents |
| [DECISIONS.md](DECISIONS.md) | Options the AI suggested, what was chosen and why |
| [PROMPTS.md](PROMPTS.md) | A weak prompt made better, and a mistake the AI made |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | How the app works |
| [docs/ISSUES.md](docs/ISSUES.md) | Known problems and limits |
