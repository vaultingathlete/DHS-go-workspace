---
type: note
status: active
created: 2026-11-14
updated: 2026-11-14
lang: en
tags: [meta, lessons]
---

# Lessons

What already failed once, so it does not fail twice. This is **evidence, not a rulebook** — the imperative rules live in [[Agent brief]] and [[Conventions]]. Here they are dated, and the reasoning survives the rewrite.

Read §Standing before a pass. Append to §Log only when something broke or surprised you; a pass that went as expected teaches nothing.

## Standing

| # | Finding | Since |
|---|---|---|
| L1 | PDF text: `pdftotext -layout <file> -` is the default on the hub. Czech comes out **NFD** — normalise to NFC before grep. `90 Meta/tools/pdftext.js` is the fallback only; it drops letters and breaks tables. | 2026-11-13 |
| L2 | Two IS systems are two logins: `is.mendelu.cz` (`.secrets/is-state.json`) and `is.muni.cz` (`.secrets/is-muni-state.json`, `--is muni`). GET only, host allowlist, 1.2 s between requests. | 2026-11-13 |
| L3 | Sync is plain `git` over `vaultingathlete/school-vault`. `tools/gh/git.sh` was never committed. On the hub the token sits in `.config-gh/hosts.yml` beside the clone and the repo-local helper reads it; elsewhere `~/.config/gh/hosts.yml`. | 2026-11-02 |
| L4 | Calendar has one source: `90 Meta/Kalendář.yaml` → `school-calendar.ics` + `.json` → Google `School – DSH`. Registered sittings only. The app-created scope cannot touch personal events. A Testing-mode refresh token dies after 7 days → `node .tools/gcal-auth.mjs`. | 2026-11-13 |
| L5 | `70 Attachments` is versioned on purpose (~265 MB). One 123 MB lecture MP3 stays outside git in `.tools/cache/muni/media/`. | 2026-11-13 |
| L6 | Obsidian has **no Dataview**. A commented `dataview` block renders as nothing; any dashboard must be plain Markdown or generated between markers. | 2026-10-31 |
| L7 | Hand-typed tables go stale in days: [[Home]]'s deadline table was written 10. 11. and was already wrong on 14. 11. Deadlines are now rendered from `90 Meta/Termíny.yaml`; derived facts get generated, not typed. | 2026-11-14 |
| L8 | School PDFs contradict each other and UIS — ST is 18. 11. 08:20 in UIS but 20. 11. in the dálkaři conditions; AZD has one corrective term in one document and two in another. UIS registration is binding, the conflict is flagged, never silently resolved. | 2026-11-13 |
| L9 | MUNI deadlines come from course materials. The syllabus page carries none, so an empty *Konec semestru* is not "no deadlines". | 2026-11-13 |
| L10 | A commit hash written into a state note is stale the moment it is pushed. Cross-check `git log --oneline -1` and `git status` instead. | 2026-11-02 |
| L11 | `Where we are` at its twelfth rewrite had become three things at once — state, environment findings, open items — and re-explained the same hub quirks every pass. State is now split per area; findings live here. | 2026-11-14 |

## Log

### 2026-11-16 · Pět kopií přehledu

- **What:** při vývoji dnes vzniklo šest commitů `Dnes: 2026-11-16` a každé spuštění poslalo na Telegram další kopii. Doručení neznalo pojem „už odesláno".
- **Learned:** „spustit znovu" a „poslat znovu" nejsou totéž; dokud si doručovatel nepamatuje den, je každé ruční spuštění nová zpráva.
- **Rule:** doručovatel si drží stav posledního odeslání (`.tools/cache/dnes-sent.json`) a opakuje jen s `--force`; záložní plán začíná kontrolou toho stavu, aby timer a chat neposlaly dvakrát.

### 2026-11-16 · Denní rutina tiše nestartovala

- **What:** plán na 07:00 se 15. i 16. 11. nespustil. Dnešní occurrence se doručil až v 08:11 — ve chvíli, kdy jsem na schedule sáhl jinou akcí. Ranní běh pak spadl hned na kroku 1: `git pull --rebase` odmítl necommitnutou práci ve stromu.
- **Learned:** (1) plán žije v procesu harnessu. Když app neběží, nedoručí se nic, a po restartu se časovač znovu nenastaví, dokud se seznamem plánů nepohne jiná akce. (2) Rutina, která nepřežije špinavý strom, není rutina — a `git add -A` by v takovém stromu commitl cizí rozdělanou práci.
- **Rule:** spouštěč automatizace nesmí záviset na otevřeném GUI. Automat, který commituje, smí sáhnout jen na svoje soubory.
- **Resolution (16. 11., on request):** cizí rozpracovaná práce šla do dvou samostatných commitů (`Meta: Obsidian — ribbon zapnutý`, `SUSK_01: návrh titulu recenze — Crary, odevzdáno 15. 11.`), teprve pak `git pull --rebase` a vlastní `Dnes:`. Špinavý strom se tedy řeší commitem po jednotlivých věcech, ne `git add -A` přes cizí soubory — a až po výslovném pokynu, ne z vlastní iniciativy.

### 2026-11-14 · Dashboard

- **What:** `90 Meta/tools/dashboard.py` renders `school-dashboard.html` beside the vault — what needs you, the next 7 days, the next 30, and one next step per area. `--serve` renders on every request, so an open tab cannot go stale.
- **Learned:** six waiting bullets read as six crises. The first screen has to cap at four and hide the rest behind a toggle, or the page becomes one more list to avoid.
- **Rule:** a dashboard answers "what now" above the fold; everything under it is reference. If it needs scrolling to be useful, it is a report, not a dashboard.

### 2026-11-14 · Termíny rendered, not typed

- **What:** `90 Meta/Termíny.yaml` as the single source, `90 Meta/tools/deadlines.py` as the renderer; the tables in [[Home]] and [[S3 - ZS 2026-27]] are generated blocks now.
- **Learned:** the two hand tables had already diverged — Home said `16.–22. 11.` for the ST test, S3 said `18. 11. 08:20`, and each had rows the other lacked. Not carelessness: duplication.
- **Rule:** a fact that has to appear twice gets one source and a renderer. Generated blocks are never edited; `--check` is how you find out someone did.

### 2026-11-14 · Lessons file and per-area state

- **What:** this file, `Where we are - <Area>.md` in four folders, and the global [[Where we are]] cut down to an index plus cross-cutting facts.
- **Learned:** the state note was carrying the environment's memory. Anything true for weeks — pdftotext, credentials, sessions — belongs in findings, not in a note that gets overwritten every pass.
- **Rule:** one task per pass; at the end, overwrite the state of the area you touched, not the whole world.

### 2026-11-13 · Twelfth pass — EBC-ST test prep

- **What:** plan rebuilt around the real sitting (18. 11. 08:20), decision tree and formula sheet, four PDFs imported.
- **Learned:** `pdftext.js`, written on 9. 11., was a dead end — `pdftotext -layout` was better on every file tried. Three scope conflicts were flagged instead of guessed.
- **Rule:** extract with pdftotext first; when two official sources disagree, quote both and say which one the plan follows.

### 2026-11-13 · Eleventh pass — MUNI scrape

- **What:** second study wired in: five courses, 26 credits, 174 files, its own login.
- **Learned:** MUNI's syllabus page has no dates; the dates sit in the course materials. Scraping only the page produced an empty exam table that looked like a fact.
- **Rule:** a page that renders empty is not evidence of absence.

### 2026-11-10 · AZD missed midterm

- **What:** the průběžný test on 9. 11. was missed, and the corrective-term rules contradict each other between documents.
- **Learned:** two documents, two answers, no registration — the calendar was right to be empty.
- **Rule:** no registered sitting, no calendar event. Ask the teacher; don't infer from the syllabus.

### 2026-11-02 · Syncthing retired

- **What:** every device moved to the git loop; Syncthing stopped.
- **Learned:** a second transport doubles the conflict surface, and its markers (`.stversions`, `DO_NOT_DELETE`) outlive the tool.
- **Rule:** git is the only transport. A Syncthing marker is a stray, not a signal.

## Adding an entry

Newest first, dated, three lines: what happened, what it taught, what changes. If a lesson graduates into a standing rule, put the rule in [[Agent brief]] or [[Conventions]] and leave the evidence here — the imperative should exist once, not twice.
