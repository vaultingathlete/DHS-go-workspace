---
type: note
status: active
created: 2026-11-16
updated: 2026-11-16
lang: en
tags: [meta, grades, uis]
aliases: [Známky, Body, Výsledky, Hodnocení, Klasifikace, Kde najít známky, Grades]
---

# Grades and points — where to look

> **Hledané termíny:** známky · body · výsledky · hodnocení · klasifikace · test · písemka · zápočet · UIS · e-mail.
> This note exists so a cold chat can answer "what did I get in X" without guessing. Results live in two places: UIS and the automatic UIS mail.

## The 60-second answer

1. **Partial points / credit tests** — UIS → *My lectures sheet* → course → assessment sheet (`Průběžné hodnocení`). A test score appears here first.
2. **Final grade** — UIS → *E-study record* → `Result` column. Blank means "not graded yet", not "failed".
3. **Fastest confirmation** — school mail from `no-reply@node.mendelu.cz`, subject `Zadání průběžného hodnocení předmětu …` or `Změna …`. The body names every column and value.

## UIS — exact paths

Base: `https://is.mendelu.cz/auth/`

| What | URL |
|---|---|
| My lectures sheet | `student/list.pl?studium=150715;obdobi=829` |
| One course's assessment sheets | `student/list.pl?studium=150715;obdobi=829;predmet=<id>;prubezne=1` |
| E-study record (final grades) | `student/pruchod_studiem.pl?studium=150715;obdobi=829` |
| Course syllabus (max points, weights) | `katalog/syllabus.pl?predmet=<id>;obdobi=829` |
| Course Attainment Evaluation | `student/hodnoceni.pl?fakulta=2;obdobi=829` — **fails until the period is completed**; do not use mid-semester |

**Course IDs for S3 / WS 2026-27** (verify in `list.pl` when the period changes):

| Course | `predmet` |
|---|---|
| EBC-MA | 162667 |
| EBC-ST | 162666 |
| EBC-AZD | 162664 |
| EBA-OA | 162665 |
| EBC-DS | 163991 |
| EBC-FU | 164067 |

Study `150715`, period `829`.

Fetch with the saved session, not by hand:

```
node .tools/is-get.mjs "https://is.mendelu.cz/auth/student/list.pl?studium=150715;obdobi=829" --print
```

Session: `.secrets/is-state.json` (created by `node .tools/is-login.mjs`; see [[Setup]] §8). If the output is a login page, the session expired — re-run the login, don't guess.

## School mail — the automatic UIS trail

OWA: `https://outlook.cloud.microsoft/mail/?realm=mendelu.cz` (session `.secrets/owa-mendelu.json`).

Search these exact strings:

- `Zadání průběžného hodnocení` — points were entered.
- `Změna průběžného hodnocení` — points were changed.
- `náhledy do zápočtové písemky` — the teacher says results are in the system and when the paper can be inspected (no points in this one).
- the course code (`EBC-MA`) — narrows the list.

UIS mails arrive when the teacher saves the sheet. They are more reliable than the vault, which only knows what someone wrote down.

## Reading the numbers

- **Partial tests are points, not a grade and not a percentage.** `9` in `test1` means 9 points in test 1. `Total` is the sum of the entered columns, not a grade.
- **Final grade is a letter** (A–F) in the `Result` column; store it as `grade: B` in the course note, per [[Conventions]] §Grades.
- **The assessment sheet does not show the maximum.** Max points and thresholds are in the course note / syllabus. Never infer "9 must be 9/25" from the number alone.
- **Blank `Result` ≠ fail.** It means the teacher has not closed the course yet.
- **Activity may sit in a separate column** and may or may not count toward the credit; check the course requirements, not the total alone.

## Worked example — EBC-MA, 16. 11. 2026

The first credit test shows the whole path:

- UIS `list.pl?…;predmet=162667;prubezne=1` → `Průběžné hodnocení` → `t1 = 9`, `Total = 9`.
- Mail 11. 11. 2026 09:59, `Zadání průběžného hodnocení předmětu Makroekonomie 1`: `"9" (sloupec test1)`.
- Credit needs 30 points from the semester's work; 21 to go. The second test is 16. 12. The January corrective test is open only from 10 points in the tests, so 9 is just below that gate.

This is a snapshot, **not a permanent record**. When the second test is graded, update [[EBC-MA]] and the `Where we are - Courses` line, and leave this example as a pattern (or replace it with the newer one).

## Rules for a cold chat

1. Check UIS first, mail second, vault third. The vault lags; UIS does not.
2. Never answer "you got X" from a note without checking the date on it.
3. Don't open `hodnoceni.pl` mid-semester; it errors by design.
4. Don't put cookies, tokens or session files in the vault. `.secrets/` stays outside.
5. After finding a result, update the course note and the state line; that is what makes the next chat cheap.
6. GET only. Reading UIS is fine; registering, submitting or changing anything is not ([[Agent brief]]).
