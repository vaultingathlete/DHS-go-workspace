---
type: note
status: active
created: 2026-11-02
updated: 2026-11-30
lang: en
tags: [meta, state]
---

# Where we are

Cross-cutting state only. Overwritten at the end of every session; the state of the work sits next to the work, and what failure already taught sits in [[Lessons]]. If a fact here would still be true next month, it belongs in [[Lessons]] §Standing instead.

Reading order for a cold session: [[Agent brief]] → this → [[Lessons]] §Standing → the one area state you were given.

**Rewritten:** 2026-11-30 (fourteenth pass). This pass added the follow-up ledger (`80 Career/Pipeline.yaml`), its renderer (`90 Meta/tools/followups.py`), stale-state warnings in the daily brief, a wider Telegram budget so the brief is not cut mid-section, and the job-search playbook/skill with a posting sanitizer and a read-only jobs.cz/prace.cz radar, phone calendars synced directly to Google (`School – DSH` and `DSH – fokus`) with reminder overrides, and a Google token health check, and a `## Health` section in the morning brief for tools and accesses. Commits are all named `Meta: …` — `git log` is the list, not this note (L10).

## Area state

| Area | State note | Verified |
|---|---|---|
| Courses | [[Where we are - Courses]] | 2026-11-14 |
| Writing | [[Where we are - Writing]] | 2026-11-14 |
| Research | [[Where we are - Research]] | 2026-11-14 |
| Career | [[Where we are - Career]] | 2026-11-14 |
| Meta and tooling | this note | 2026-11-14 |

A state note whose `verified:` is older than ~14 days is flagged in [[Dnes]]; older than ~30 days is suspect — re-verify before trusting it.

## Now

- **Zkouškové období:** 30. 11.–13. 12. opravné termíny EBC-ST; 7.–13. 12. EBC-FU e-test; 14.–20. 12. zápočty a závěrečné testy. Detaily v [[Home]].
- **Follow-upy:** `80 Career/Pipeline.yaml` je jediný zdroj; `90 Meta/tools/followups.py` generuje tabulku v [[Applications]] a řádky do [[Dnes]]. Otevřený záznam bez `due`/`next_action` neprojde.
- Deadlines are generated now: `90 Meta/Termíny.yaml` → [[Home]] and [[S3 - ZS 2026-27]], via `90 Meta/tools/deadlines.py`. The other hand-typed tables (credits, points, the weekly plan) are still typed — L7 applies to them too.
- Stale state notes are marked in [[Dnes]] with `(stav k …, N dní)`; a 14-day-old `verified:` is enough to flag it.

## Settled — don't reopen

- Sync is git over the private repo `vaultingathlete/school-vault`. Syncthing was retired on 2. 11. on every device; there is no second transport.
- Semester is **S3 ZS 2026-27**: six courses, 30 credits, all six `zk`. Second study: FF MU B-INME, five courses, 26 credits.
- `70 Attachments` is versioned on purpose; the single 123 MB MP3 is the documented exception.
- Calendar holds registered sittings only, and `90 Meta/Kalendář.yaml` is the only source.
- Environment quirks — pdftotext, credentials, two IS sessions, no Dataview — live in [[Lessons]] §Standing. Don't restate them here.

## Open across areas

- **13 credits above the plan** (154 + 13 povinně volitelných = 167 of 180). Verify in UIS which courses fill it; don't leave it to S6.
- **The renderer runs on the hub only.** A phone edit to `Termíny.yaml` waits for the next hub render; the block footer names its source, so the wait is visible rather than silent.
- **The state split is new.** Watch for two failure modes: an area state that nobody overwrites (stale), and an area state that grows into a second [[Where we are]]. If a third happens, fold that area back in.
- Nothing is half-written. The crash on 14. 11. happened before the first write, tree was clean, and the pass was re-run from `af45436`.

## For the next session

1. `git pull --rebase` before reading anything. If it fails with `could not read Username`, the credential is missing — [[Setup]] §6.
2. Read [[Agent brief]] → this → [[Lessons]] §Standing → the area state you were given. Nothing else.
3. Do the one task. At the end, overwrite that area's state, and append to [[Lessons]] only if something broke or surprised you.
4. Commit in named steps, push.
