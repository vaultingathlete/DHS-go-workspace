---
type: note
status: active
created: 2026-11-02
updated: 2026-11-13
lang: en
tags: [meta, state]
---

# Where we are

One screen, overwritten at the end of every session. A new chat reads [[Agent brief]], then this, then stops reading. That is the entire memory — everything else is in the vault, and the vault is the thing that survives. [[Start here]] holds the paste-ready first message.

**Rewritten:** 2026-11-13 (eleventh pass) · `main` pushed · top `Meta:` commit is this note; below it the MUNI content pass and the tooling/calendar passes.

## Settled — don't reopen

- Sync is **git over the private repo** `vaultingathlete/school-vault`. Syncthing is retired on every device; no second transport.
- **Plain `git`, no wrapper.** `tools/gh/git.sh` does not exist and never did; on the hub the token sits in `.config-gh/hosts.yml` beside the clone and git reads it through a repo-local helper ([[Setup]] §8); a machine with a system `gh` still uses `~/.config/gh/hosts.yml` + `~/.git-credentials`. Recovery snippet is in [[Setup]] §6.
- `70 Attachments` is versioned on purpose. ~265 MB after the MUNI scrape (2026-11-13): 174 MUNI files in five course folders, plus the MENDELU material. One 123 MB lecture MP3 stays outside git in `.tools/cache/muni/media/` because GitHub rejects files over 100 MB.
- **Two IS systems, two sessions.** MENDELU (`is.mendelu.cz`, `.secrets/is-state.json`) and MUNI (`is.muni.cz`, `.secrets/is-muni-state.json`) are separate logins; the default for every `is-*` script is still MENDELU, `--is muni` switches.
- Semester is **S3 ZS 2026-27**: six courses, 30 credits, no zápočet, all six end in `zk`.
- Vault is plain markdown. No Obsidian Sync, no subscriptions — see [[Cost plan]].
- **Reading week (2.–8. 11.) is over.** Week 8 started Monday 9. 11.; the `Trh práce` lecture is Wed 11. 11.
- **MA tests happen in the seminar you're enrolled in**, i.e. **Monday 15.00, Q44, Náplava** — not on the lecture date. Both the semester note and the plan said `11. 11.` and were corrected.
- **PDF text is extractable faithfully on the hub.** `pdftotext -layout <file.pdf> -` (poppler 26.01, installed system-wide) reads a deck in milliseconds and keeps tables; `pdfinfo` and `pdftoppm` are there too, and `soffice --headless -env:UserInstallation=file://<writable dir> --convert-to pdf` turns docx/pptx into PDF. `90 Meta/tools/pdftext.js` stays only as a fallback for a machine without poppler — its output drops letters and breaks tables. Two gotchas: Czech diacritics come out **NFD** (`ř` = `r` + combining caron), so normalize before `grep` with `python3 -c 'import sys,unicodedata;print(unicodedata.normalize("NFC",sys.stdin.read()))'`; and the system `python3` has no pip — the venv in [[Setup]] §8 does. **The earlier "no pdftotext / no Python" claims were true of the old mobile sandbox, not of this machine** — the two 2026-11-09 passes below wrote from general macro when the slides were one command away.

## Done this pass (2026-11-13, 11th)

Question: *„i want to scrape is.muni.cz for my other studies as well"*

- **The other study found:** FF MU `B-INME_` / `FBINMEkJ`, kombinované studium, 1. semestr, podzim 2026, UČO 601059. Five courses, **26 credits**, zero earned, no fees. This is the second current study beside PEF MENDELU.
- **Tooling is now two-host:** `.tools/is-systems.mjs` holds both profiles; `is-login.mjs`, `is-get.mjs` and `is-map.mjs` accept `--is muni`; the MUNI session is `.secrets/is-muni-state.json` (0600). The MENDELU path and default are unchanged.
- **New `muni-scrape.mjs`:** reads `student/studijni_materialy`, follows the `dok/rfmgr` tree for every course (including `um`, `op`, `ode`, `odp`), downloads to `70 Attachments/<KÓD>/`, hash-dedupes, retries ECONNRESET. Run: `node .tools/muni-scrape.mjs --is muni --write`.
- **Result:** 239 download links → **174 files, 171 MB** in five folders; 80 duplicate links skipped. The 123 MB `prednaska07.mp3` was moved to `.tools/cache/muni/media/TIM_BK_001/` and audio/video is now in `.gitignore` — it would have broken the push.
- **New notes:** [[MU S1 - ZS 2026-27]], five course notes and five material indexes under `20 Courses/`; [[Courses]] and [[Home]] link the second study.
- **Terms:** as of 13. 11. 2026 **no exam terms are posted** — *Konec semestru* is empty. TIM_BK_003 has two assignments (rešerše 2–3 NS, téma proseminární práce) but only „stanovený termín“, no date. The dates were not invented; they are an open item.
- **Not touched:** MENDELU courses, PDFs and deadlines. The EBC-ST test (16.–22. 11.) is still the next prep target.

## Done this pass (2026-11-13, 10th)

Otázka: *„scrape all of the files from the courses … and add them“* + kalendář.

- **IS relace:** přihlášení přes `node .tools/is-login.mjs` (session v `.secrets/is-state.json`, 0600). Čtení jen `is.mendelu.cz`, GET, 1,2 s mezi requesty. Ověřeno: `/auth/` vrací 200 a jméno studenta, takže relace funguje.
- **Materiály z dok_serveru:** `node .tools/is-scrape.mjs --write` prošel kořeny šesti předmětů a jejich podsložky (přednášky, cvičení, zadání). Přidáno **36 souborů** do `70 Attachments/<KÓD>/`, šest commitů. Hash dedupe přeskočil 92 duplicit; 57 „download-*“ souborů byly HTML stránky prohlížeče, ne dokumenty — smazány a skript je teď přeskakuje podle `Content-Type`.
- **Kalendář:** zdroj `90 Meta/Kalendář.yaml` → `school-calendar.ics` (telefon, bez přihlášení) a Google sync do nového kalendáře `School – DSH` (12 událostí). Osobní kalendář jen pro čtení (scope), zápis jen do tohoto jednoho.
- **Kalendář:** `School – DSH` má 7 událostí — **jen přihlášené termíny** (ST zápočtový test 18. 11. 08:20) a deadline okna (MA písemka 16. 12., seminář, DS, AZD, OA, FU e-test). Ostatní termíny z UIS zůstávají jen jako přehled v [[S3 - UIS termíny]]; do kalendáře se nepřidávají, dokud na ně není přihláška.
- **Co zůstalo:** ST test 18. 11. 08:20 potvrzen; příprava nezačala. Claude/Codex subagenti vypnutí (free plán).

## Earlier pass (2026-11-13, 9th)

Question: *„lets do all of the suggestions in order from 1 to 8"* — tooling only, no study content touched.

- **Harness:** enabled `session-search` (agents can search earlier sessions), `session-titles`, and persistent terminals. Installed the **Claude Code** and **Codex** subagent backends. Plugin installs were blocked because `pnpm` does not exist on this box — fixed by installing pnpm 12.18.0 into `.tools/` and setting `plugin-manager.pnpmCommand` in the web profile patch.
- **Machine:** `pandoc 3.14` at `.tools/bin/pandoc` (Markdown ↔ DOCX), a `.venv/` with pip 26.3 + `python-docx`, `openpyxl`, `pypdf` (system python3 ships no pip), and **Zotero** in the app grid (`~/.local/opt/zotero`).
- **Correction:** the PDF-extraction bullet under *Settled* said this machine had no `pdftotext` — it does. Fixed there, with the NFD gotcha and the workable LibreOffice invocation.
- **Reversed the same day:** Claude Code needs a **paid** Claude plan (Pro/Max, or API credits) and Codex needs a paid ChatGPT plan — a free Claude account covers neither. Both bundles are installed but **switched off**, and the CLIs stay in `.tools/` (1.06 GB, kept deliberately, cheap to delete) for the day a plan exists; [[Setup]] §8 has the two-step re-enable.
- **Not touched:** courses, PDFs, deadlines. [[EBC-ST]] test (16.–22. 11.) is still the next prep target.

## Earlier pass (2026-11-13, 8th)

Question: *„fix the mismatch with this machine being the main hub in mind"* — meta only, no study content touched.

- **This Linux box is now the hub**, documented in [[Setup]] §8: clone at `/home/me/Documents/deepseek-harness/default-workspace/school-vault`, `gh` installed into `.tools/` because there is no root (`sudo` blocked by `no_new_privs`; no `apt`, no `snap`), token in `.config-gh/hosts.yml` beside the clone, and a repo-local `credential.helper` (`.tools/gh-credential.sh`) so plain `git pull` / `git push` work without `~/.config/gh`.
- **Stale machine references fixed** in [[Start here]] (`/workspace/try` → the hub path, both boilerplate blocks) and in the token paragraph of [[Agent brief]] §Sync. The old `~/.config/gh` + `~/.git-credentials` route is kept as the "other machine" case; the phone's Obsidian Git token is untouched.
- **Verified before writing:** `git pull --rebase` (already up to date), clean tree, `git push --dry-run` accepted, token scopes `repo` + `read:org`.
- **Not touched:** course notes, PDFs, deadlines. [[EBC-ST]] test (16.–22. 11.) is still the next prep target; the AZD corrective term still waits on UIS.

## Earlier pass (2026-11-11, 7th)

Question: *„find me videos or podcasts to listen to that contain information I'll need for my exams"*

- **New note [[Zdroje - videa a podcasty]]** — Czech audio/video mapped onto the two real exams: EBC-ST (16.–22. 11., 30 b) and EBC-MA 2nd test (16. 12.). Linked from both course notes.
- **The find that matters:** **FIS VŠE, předmět 4ST201 Statistika** (Ing. Tomáš Karel) — a complete Czech university statistics course, 23 videos in 4 parts, free. The lecturer and the 4-part structure are stated in the video descriptions, not guessed. It maps almost 1:1 onto the ST point breakdown: 1.4–1.5 descriptive, 2.5 conditional probability, 2.6 discrete, 2.7 continuous, 3.1–3.2 estimation.
- **ekofun** (@ekofun) supplies the short 2–7 min macro videos (multiplikátor, IS-LM, trh peněz, J křivka) — useful before a lecture, not instead of it.
- **Two traps found and recorded:**
  - **`ekofun.cz` is no longer an education site** — the domain now serves a Mostbet casino landing page. The YouTube channel is intact; the domain must not be opened. This is the kind of thing a fresh session would link blindly.
  - **`cnb.cz.net` is a fake domain** that surfaced in search results. Official audio is `cnb.cz` → ČNBvlog + the Spotify show linked from it.
- **Honest gaps stated in the note:** no Czech video exists for *přípustná chyba* (3 b) — it is one rearrangement of the interval formula; and the Gretl videos that exist are econometrics/regression, not `Nástroje → Statistické tabulky`, so that path still has to come from the seminar.
- **Caveat written into the note:** every link, author and length was verified 2026-11-11 via YouTube oEmbed (nothing dead), but **the videos were not watched** — the mapping is by title and description. Say so; do not oversell.
- Recorded in the note: VŠE writes the quantile `z`, Mendel writes `u` — same thing, different letter (the same symbol trap as `Y`/`Q`, `A`/`T`).

## Earlier pass (2026-11-10, 6th)

Question: *„pravděpodobně jsem měl včera psát test z AZD, ale zapomněl jsem — jaké to má následky?"*

- **The vault was wrong: the AZD dates were in the vault all along.** The course note said "termíny neznámé", but `AZD - P01` (first lecture deck, generated 28. 9. 2026) states Test 1 = week 6, cvičení, 40 b, topic *Data a databáze*; project due week 13; Test 2 in the exam period, 40 b; minima 20/20/10 and ≥60 total.
- **The test was Monday 9. 11., 11.00, Q08 — yesterday.** The teacher's "week 6" is the 6th week of *teaching*: AZD started 28. 9. (P01 generated 13:41 that day, before the 17.00 lecture; P04 generated 18.–19. 10. for the 19. 10. lecture), so the 6th class after reading week is 9. 11. Official semester week 6 was 26. 10. — that is why the date looked "unknown". **UIS still has to confirm the exact and the corrective term.**
- **Consequence, now written into [[EBC-AZD]] and [[S3 - ZS 2026-27]]:** 0/40 is not an automatic F — there is 1 corrective term (syllabus) — but the 20/40 minimum is a hard gate: without it the course is F whatever the project and final test say. Project + final max 60, all worthless if the midterm minimum fails.
- **Contradiction recorded:** syllabus = 1 corrective term for the midterm; slide P01 = "1 regular + 2 corrective for every test". Ask Třináctý/Turčínek.
- Updated [[EBC-AZD]] (new *Termíny* section, project date, minimum sum), [[S3 - ZS 2026-27]] (deadlines, assessment table, exam line, AZD week note), [[Home]] (deadline rows).

## Earlier pass (2026-11-10, 5th)

Question only, no new notes: *„čekají mne tento týden testy?"*

- **Answer: this week (week 8, 9.–15. 11.) has no test left.** The only one was the EBC-MA 1. zápočtová písemka — Monday 9. 11., 15.00, Q44 — and that date passed yesterday. The rest of the week is teaching: ST lecture Tue 10.00, ST seminar Tue 15.00 (bodové a intervalové odhady, Gretl kvantily), MA lecture Wed 10.00 (trh práce), plus the DS/FU/OA blocks.
- **The real test is next week:** EBC-ST zápočtový test, week 9 (16.–22. 11.), 30 b, min. 15 b, written in the studovna on a term registered in UIS. 17. 11. is a state holiday, so that week is short. Taken from the ST harmonogram PDF, not memory: `9. týden (16.11.–22.11.) … zápočtový test ve studovně – na termín zapsat přes uis`.
- **The one thing that can quietly go wrong this week is the UIS registration.** The official *Informace k zápočtovému testu* says every sitting, regular or retake, requires signing up in advance.
- **Fixed a stale line** in [[S3 - ZS 2026-27]]: the intro still read `Dnes jsme v 6. týdnu` (written in week 6, never updated). Now week 8 with the date, so a fresh session is not told the wrong week. The MA 1st-test row is marked `termín proběhl 9. 11.` — the date passed, not "passed".
- Nothing else touched. No new note: ST prep already has a dated day-by-day plan in [[Z01 - Zápočtový test]] for exactly this week, so a second copy would only drift.

## Earlier pass (2026-11-09, 4th)

- **New note [[Přehled témat - Makroekonomie 1]]** — the whole course in one map: 12 okruhů, each with *jádro → vzorce → past*, plus a quick formula index and a "what the exam looks like" block.
  - Okruhy 1–6 are transcribed from P01–P05 and C02–C06 (actual extracted text, not memory). Okruhy 7–12 are marked ⚠️: those lectures have not happened yet (week 9 is labour), so they are standard macro mapped onto the syllabus — honest, and the note says so.
  - Symbol trap recorded: the lecture writes `Q* = T · f(K, L, A)` with `T` = technology, `A` = natural resources; [[Vzorce - Makroekonomie 1]] uses `Y` and `A` = technology. Same content, different letters.
- **Two lecture PDFs were misnamed and are renamed** (deck title ≠ filename):
  - `P03 - AS-AD, rovnováha, růst a cykly` → `P03 - Růst a hospodářské cykly` (the deck is Přednáška 3 on growth and cycles).
  - `P05 - Hospodářská politika` → `P05 - Trh práce a nezaměstnanost` (the deck is Přednáška 5 on the labour market; it contains no fiscal or monetary policy at all, one mention of `fiskální`).
  - All 6 referrers updated: [[EBC-MA]], [[Vzorce - Makroekonomie 1]], [[Písemka 1 - patnáctiminutový drill]], [[Reading week - co umět]].
- **`90 Meta/tools/pdftext.js` saved** so the next session doesn't rediscover the extraction dead end.
- [[EBC-MA]] links the new note from *Materiály → Vlastní* and from *Okruhy*.

## Earlier passes (2026-11-09, 1st–3rd)

- **14:50 — [[Vzorce - Makroekonomie 1]]**: whole course as formula → meaning → trap, with a "co se plete nejvíc" list and numeric checks. Written minutes before the 15.00 test, so the chat told him not to read it then.
- **14:45 — [[Písemka 1 - patnáctiminutový drill]]**: cram sheet for C02–C05, five point-deciding traps.
- **Morning — [[Reading week - co umět]]**: split what reading week feeds (autocorrection test → the 9. 11. written test; the two articles → seminar in week 11), both readings mapped to the nine questions, `W/P = MPL` bridge flagged as our interpretation. Date fix `11. 11.` → `9. 11.` in [[Reading week plan]] and [[S3 - ZS 2026-27]].
- **2026-11-09 earlier still:** sync fix (`tools/gh/git.sh` removed from the brief, credential recovery documented and tested), [[Start here]] created, this note unpinned from a stale hash.

## Open

- **MUNI exam terms are not posted yet (13. 11.).** *Konec semestru* is empty; the IS help says terms appear at least two weeks before the exam period. Re-check in December and fill [[MU S1 - ZS 2026-27]].
- **TIM_BK_003 has two undated assignments** — rešerše (2–3 NS, min. 3 sources) and the proseminární-work topic with literature. Ask Pardovičová for the dates; they are not in IS.
- **MUNI grades are 0/26** — no assessment recorded yet. Refresh `moje_znamky` after the first test.
- **174 MUNI files are unreviewed.** Some are scans/images (SUSK_04 86 MB) and `.video5` stubs; do not rename them blindly. The 123 MB audio is outside git, on the hub only.
- **How the 1st test actually went is not recorded.** He was in the seminar at 15.00 on 9. 11. Ask — what came up feeds the 2nd test (16. 12.).
- **Okruhy 7–12 in the overview are ⚠️ placeholders.** After the lectures in weeks 10–14, replace them with what was actually said (the extraction tool makes that cheap).
- **Week-11 seminar text prep** — nine questions summarised, not answered. He answers them; that is the assignment.
- **PDF not exported** for [[CV - Populo]]. No PDF tool here; text is ready.
- **Pick 2–3 subjects** in [[CV - Populo]] before sending.
- LinkedIn profile still missing — [[CV]] → Co ještě chybí.
- Phone clone: status unknown from here; steps in [[Setup]] §7.
- **13 credits above the plan:** `Ověř v UIS`.
- **AZD průběžný test: missed on 9. 11.** He was not at the 11.00 seminar. Waiting on: UIS term (regular/corrective), whether Třináctý allows using the corrective sitting, and whether the "2 corrective" slide or the "1 corrective" syllabus applies. The project (20 b, due 14.–20. 12.) is the part fully in his control.
- **[[Zdroje - videa a podcasty]] is unwatched.** Links, authors and lengths are verified; the content mapping is by title/description. After the ST test, keep the two or three videos that actually helped and delete the rest — a link list nobody prunes becomes clutter.
- Nothing half-finished in the files. No uncommitted work, no note mid-rewrite.

## Next

For you, nearest first (from [[Home]]):

1. **AZD — corrective midterm term** (date in UIS; ask Třináctý today). 40 b, min. 20; without it the course is F.
2. **16.–22. 11. — EBC-ST zápočtový test** (30 b, min. 15), sign up in UIS. This is the next prep target — same treatment as MA: read the PDFs, build the sheet, no guessing.
3. 30. 11.–6. 12. — seminar discussion of the two reading-week texts (verify the week with the teacher).
4. 16. 12. — EBC-MA 2. zápočtová písemka; it should cover okruhy 6–12, so [[Přehled témat - Makroekonomie 1]] is the starting point.
5. **MUNI:** v prosinci zkontrolovat zkouškové termíny a termíny úkolů v TIM_BK_003; materiály už jsou v `70 Attachments/`.

For the next session:

1. `git pull --rebase` before reading anything. If it fails with `could not read Username`, the credential is missing — [[Setup]] §6, one snippet.
2. Do the one task you were given. Don't tour the vault to look busy.
3. Overwrite this note — date, commit, what changed, what's next — then commit and push.
