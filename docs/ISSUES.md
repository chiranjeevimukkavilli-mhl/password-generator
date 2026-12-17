# Issues

Problems and improvement ideas, one entry each. Change the status in place.

Status: **open** (nothing done), **accepted** (agreed, not built), **fixed**, **deferred**
(parked by decision), **closed** (not an issue).

| ID | Area | Issue | Status |
| --- | --- | --- | --- |
| I-01 | Strength | Digits-only passwords are rated too high: 12 random digits usually score 4, because `zxcvbn` hardly counts which character types are used | deferred: known limit, no second formula |
| I-02 | Personal details | Not found inside a longer password: a date without zeros or with a month name (`7894`, `7Aug`), and a word with swapped characters or written backwards (`Pr1y@`, `ayirP`) | deferred: known limit |
| I-03 | Strength | A common name with a simple ending can pass: `Lavanya@123` scores 3. `zxcvbn` knows mostly names from the United States; 19 of 49 common Indian names are in none of its lists | accepted: [DECISIONS.md](../DECISIONS.md), entry 7 |
