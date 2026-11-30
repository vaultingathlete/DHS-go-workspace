---
type: note
status: active
created: 2026-10-31
updated: 2026-11-16
lang: en
tags: [meta]
---

# Conventions

Short enough to actually follow. If a rule here stops making sense, change the rule — don't quietly break it.

## Folders

| Folder | Holds | Does not hold |
|---|---|---|
| `00 Inbox` | unsorted capture, one-line thoughts | anything older than a week |
| `10 Semesters` | one note per semester: courses, points, exams, goals | course content |
| `20 Courses` | one subfolder per course code: briefs, lecture notes, exam prep | the essay prose |
| `30 Writing` | the prose you iterate on, mirroring course codes | assignment briefs |
| `40 Research` | thesis pipeline: topics, literature, data, structure, supervisor | coursework |
| `50 References` | one note per source, citation written once | course notes |
| `60 Email` | triage log and reply drafts | sent mail |
| `70 Attachments` | PDFs, images, syllabi, data files | anything that is also a note |
| `80 Career` | CV, targets, application packs (`Applications/<company>_<role>/`), interviews, internship | coursework |
| `90 Meta` | conventions, templates, agent brief, setup, session state, `calendar/` per-day briefs | coursework |
| `95 Chats` | generated mirror of assistant conversations, readable on mobile | anything edited by hand — it is regenerated |
| `99 Trash` | things being retired this month | permanent deletion |

Two splits matter:

- **`20 Courses` is the paperwork, `30 Writing` is the product.** The course note holds the syllabus, the points, the dates. The prose lives in `30 Writing/<CODE>/` and links back.
- **`10 Semesters` is the plan, `20 Courses` is the work.** The semester note answers "what am I juggling and what's at stake". It links to courses; it never duplicates them.

## Language

- **Courses and semesters: Czech.** They are Czech-taught and graded in Czech; translating the headings costs you recall at the exam.
- **Research: English.** Thesis literature is mostly English, and the pipeline notes are easier to reuse.
- **Meta: English.** This file, [[Agent brief]], [[Setup]].
- Everything carries `lang: cs` or `lang: en` so the mix stays intentional.

## Attachments

`70 Attachments/<KÓD>/` mirrors `20 Courses/<KÓD>/`. Flat, prefixed, sortable.

| Prefix | Holds |
|---|---|
| `P01` | lecture slides |
| `C01` | seminar / exercise sheets |
| `A` | admin: syllabus, course rules, schedule |
| `Sbírka`, `Vzorce` | practice collections |

`DS - P03 - Daň z příjmů fyzických osob I.pdf` — the code first, so the name is still unambiguous when the file is opened outside its folder or linked from a note.

Never `01.pdf`, `stáhnout (3).pdf`, `final_final.pdf`. A file whose name doesn't say what it is gets renamed on import, not later.

`70 Attachments/_akce/` holds non-course stuff: career events, guest lectures, leaflets.

## Filenames

- Courses: the code exactly as the school writes it — `EBC-MA`, `EBA-OA`.
- Semesters: `S3 - ZS 2026-27` (S1–S6; winter = ZS, summer = LS).
- Lectures: `L03 - 2026-10-14 - Téma`
- Assignments: `A01 - Krátký název`
- Exam prep: `Z01 - Zkouška - Makroekonomie`
- Readings: `Autor - Krátký název`
- Email drafts: `2026-10-31 - Předmět`
- Application packs: `Applications/bdo_audit-assistant/` — lowercase ASCII, hyphenated
- Research notes: plain words, no date prefix unless the date is the point.

No `final-final-v2`. If versions matter, a date does the job, and the old one goes to `99 Trash`.

## Frontmatter

Every note carries at least three:

```yaml
type: moc | semester | course | lecture | assignment | exam | reading | research | career | application | interview | state | note
status: inbox | active | draft | submitted | graded | planned | archived | dormant
created: 2026-10-31
```

Add when they apply:

```yaml
lang: cs            # cs | en
semester: S3
course: EBC-MA
credits: 6
completion: zk      # zk | záp | Bzk
due: 2027-01-15
```

Dates are always ISO (`2026-10-31`), never `31. 10.` — so sorting works and nothing is ambiguous across locales.

## State notes

`type: state` — one per area that carries work across sessions: `20 Courses`, `30 Writing`, `40 Research`, `80 Career`, plus [[Where we are]] for the cross-cutting layer. Not every folder earns one; a folder whose state is always "empty" gets a two-line note or nothing.

- **Named `Where we are - <Area>.md`**, never a second bare `Where we are`. Wikilinks resolve by name, and five identical names are a footgun.
- Frontmatter carries `area:` and `verified:` — the date the content was last *checked*, not the last time a character changed. The daily brief flags `verified:` older than 14 days; older than ~30 days means suspect, not proven.
- Four sections, always in this order: **in flight**, **waiting on**, **next step**, **don't reopen**. Overwritten, never appended.
- A state note holds only what changes. Findings that stay true for weeks go to [[Lessons]]; rules go to [[Agent brief]]. If a line would still be true next month, it is in the wrong file.

## Generated blocks

Some tables are generated, not typed. A generated block is bounded by `<!-- generated:<name> -->` and `<!-- /generated:<name> -->`, and carries its own config in the opening marker. Today that means the deadline tables, from `90 Meta/Termíny.yaml` via `90 Meta/tools/deadlines.py`, and the application pipeline, from `80 Career/Pipeline.yaml` via `90 Meta/tools/followups.py`.

- **Never edit inside a block.** The next render overwrites it; the YAML is the thing to change.
- The block's last line says where it came from and that it is generated. That footer is part of the block, not decoration.
- `--check` leaves the files alone and exits non-zero when a block is out of date. That is the signal that someone hand-edited, or that the source moved on since the last render.

## Calendar

`90 Meta/calendar/<YYYY-MM-DD>/` — one folder per day: `brief.md` (that day's four-section brief) and `data.json` (the inputs it was built from). Written by `90 Meta/tools/brief.py`, which also publishes `90 Meta/Dnes.md`. A day folder is a record, not a draft: it is never edited by hand, and older days are not rewritten. See `calendar/README.md`.

## Grades

MENDELU grades A–F, with a 60 % threshold for E and most courses requiring a minimum on each component. Store the letter, not the percentage:

```yaml
grade: B
```

Percentages go in the course note if you want them; the letter is what the transcript says.

Where results actually live — partial points, final letters, and the automatic UIS mail: [[Grades and points - where to look]].

## Links

- Wikilinks by note name: `[[EBC-MA]]`, never a relative path.
- Every course links from its semester and from [[Courses]]; every semester links from [[Home]].
- A note nothing links to is a note you've lost.
- Rename a note → update every referrer in the same pass. No exceptions.

## Writing limits

- One idea per note. Past ~800 words, it's probably two notes wearing a coat.
- No note without a `type:`. Untyped notes are invisible to every dashboard you'll ever build.
- Attachments get descriptive names, not `image-20261031-201122.png`.

## House rules

1. Nothing gets deleted. Retired files move to `99 Trash`.
2. Before rewriting anything longer than a paragraph, a copy is made (`<name> - backup.md`).
3. Email drafts go to `60 Email/Drafts/` and are never sent by an assistant.
4. Your voice is preserved unless you ask for a rewrite. A grader should hear you, not a model.
5. Syllabus facts are quoted or linked, never reconstructed from memory. If a page wasn't fetched, it says `neuvedeno`.
