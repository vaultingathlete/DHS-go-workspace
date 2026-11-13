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

**Rewritten:** 2026-11-13 (twelfth pass) · `main` pushed · this pass is five commits: `EBC-ST: plán přípravy na 18. 11.`, `EBC-ST: rozhodovací strom a vzorcový list`, `EBC-ST: materiály P03/P08/P10/C09 a odkaz na list`, `S3: EBC-ST termín 18. 11. 08:20`, and `Meta: Where we are — dvanáctý průchod` (this note). The 11th-pass MUNI commits below them are also now pushed.

## Settled — don't reopen

- Sync is **git over the private repo** `vaultingathlete/school-vault`. Syncthing is retired on every device; no second transport.
- **Plain `git`, no wrapper.** `tools/gh/git.sh` does not exist and never did; on the hub the token sits in `.config-gh/hosts.yml` beside the clone and git reads it through a repo-local helper ([[Setup]] §8). Recovery snippet is in [[Setup]] §6.
- `70 Attachments` is versioned on purpose (~265 MB after the MUNI scrape). One 123 MB lecture MP3 stays outside git in `.tools/cache/muni/media/`.
- **Two IS systems, two sessions.** MENDELU (`is.mendelu.cz`, `.secrets/is-state.json`) and MUNI (`is.muni.cz`, `.secrets/is-muni-state.json`) are separate logins; `--is muni` switches.
- Semester is **S3 ZS 2026-27**: six courses, 30 credits, no zápočet, all six end in `zk`.
- **Reading week (2.–8. 11.) is over.** Week 8 was 9.–15. 11.; week 9 is 16.–22. 11. and has the ST test. 17. 11. is a state holiday.
- **MA tests happen in the seminar you're enrolled in**, i.e. **Monday 15.00, Q44, Náplava** — not on the lecture date. The 1st was 9. 11.; the 2nd is 16. 12.
- **Calendar holds only registered sittings.** `90 Meta/Kalendář.yaml` → ICS + Google `School – DSH`; the ST event is 18. 11. 08:20, Studovna PEF. Unregistered dates stay out until there is a UIS registration.
- **PDF text is extractable faithfully on the hub.** `pdftotext -layout <file.pdf> -` (poppler 26.01) is the default; Czech diacritics come out **NFD**, so normalize to NFC before grep. `90 Meta/tools/pdftext.js` is only the fallback — it drops letters and breaks tables.
- **MUNI is the second study:** FF MU `B-INME_` / `FBINMEkJ`, kombinované, 1. semestr, UČO 601059; five courses, 26 credits, 174 files in `70 Attachments/<KÓD>/`. No exam terms posted as of 13. 11.

## Done this pass (2026-11-13, 12th)

Question: *„EBC-ST zápočtový test — 18. 11. 2026, 08:20, Studovna PEF, 30 b, min. 15. Build the prep plan and the decision/formula sheet…"*

- **Pull:** `git pull --rebase` → `Current branch main is up to date`; no conflict. Local was 2 commits ahead from the 11th pass; this pass pushed them with the new work.
- **Read:** [[Agent brief]], then this note, then the six EBC-ST sources — `P03 - Bodové odhady`, `P08 - Testování statistických hypotéz`, `P10 - Testování hypotéz (10.-12. týden)`, `C09 - Test dobré shody`, `A - Harmonogram semestru`, `A - Podmínky předmětu ZS 2026-27 (dálkaři)`. Extracted with **`pdftotext -layout`**, not `pdftext.js`. Existing `EBC-ST`/`Z01` notes were checked only for links and to avoid duplicating the old plan.
- **[[Z01 - Zápočtový test]] rewritten** for the real sitting: 18. 11. 2026, 08:20, Studovna PEF, 30 b, min. 15. Old plan (which assumed 16. 11. and ran 1.–15. 11.) replaced by a 13.–18. 11. triage: **16 b = normal distribution + interval estimates**, 14 b = descriptive + conditional probability + discrete + continuous, target 20+, minimum version for 20 min/day. Old note saved as `Z01 - Zápočtový test - backup.md`.
- **New [[Z01 - Rozhodovací strom a vzorce]]** — Part A: point/interval estimates, permissible error, sample size, Fisher Z, common traps (the 18. 11. block). Part B: hypothesis-testing framework, decision tree, tests of distribution, goodness-of-fit, contingency, one-/two-sample tests, ANOVA, nonparametric tests, a C09 map with `df`/merging, Gretl quantiles, traps.
- **`EBC-ST` updated:** exact test date, P03 Bodové odhady / P08 / P10 / C09 added to materials, link to the new sheet. **`S3 - ZS 2026-27`** ST rows changed to 18. 11. 08:20.
- **Calendar untouched.** `90 Meta/Kalendář.yaml`, `school-calendar.ics`, `school-calendar.json` and Google sync were **not** edited; the 18. 11. 08:20 event was already the only ST sitting.
- **Three things flagged, not silently resolved:**
  - **Termín:** the dálkaři conditions PDF puts the test at **20. 11. 9:00–12:50** (first ~50 min of instruction); UIS has **18. 11. 08:20**. The plan treats the UIS registration as binding and says to verify it; the calendar was not changed.
  - **Opravné termíny:** the dálkaři conditions say „opravný termín“ (singular); the Informace and the full-time conditions say **two**. The plan says two; verify with Blašková.
  - **Obsah:** the official 30-point breakdown ends at interval estimates and **contains no hypothesis testing**. P08/P10/C09 are therefore in the sheet as the exam block, not the test plan. P03 itself continues into testing after the estimates (slides 21–43), and P10 is taught **after** the test (23. 11.–13. 12.), so at most P08/C09 could be on the test — not two-sample tests or ANOVA. If the teacher confirms testing, re-weight the plan; don't assume.

## Open

- **Verify the 18. 11. sitting and the testing scope with doc. Blašková** — the plan is built on the official breakdown; the two PDF conflicts above are unresolved.
- **ST prep starts from a cold 4.5 days.** The plan's minimum version is the fallback; the 16 b normal+intervals block is the pass line.
- **AZD průběžný test was missed on 9. 11.** Waiting on the UIS corrective term (regular/corrective), whether Třináctý allows it, and whether the „2 corrective“ slide or the „1 corrective“ syllabus applies. The project (20 b, 14.–20. 12.) is fully in his control.
- **MA 1st test result is not recorded.** Ask what came up; it feeds the 2nd test on 16. 12. [[Přehled témat - Makroekonomie 1]] is the starting point for okruhy 6–12.
- **MUNI assignments are dated now.** SUSK_01: **návrh titulu recenze do 15. 11.**, finální text do **2. 1. 2027** (5 000 znaků ±10 %, cizojazyčná kniha). TIM_BK_003: **rešerše do 17. 11.** (2–3 NS, min. 3 zdroje, PDF), téma proseminární práce do **20. 12.** Dates come from the course materials, not from the syllabus page.
- **MUNI exam terms are not posted (13. 11.).** *Konec semestru* is empty; re-check in December and fill [[MU S1 - ZS 2026-27]].
- **Seminar reading-week discussion:** window 30. 11.–6. 12.; exact week to verify with the teacher. The nine questions are summarised, not answered.
- **13 credits above the plan** — `Ověř v UIS`.
- **`Z01 - Zápočtový test - backup.md`** is the pre-rewrite plan; keep it until the new one is used, then it can go to `99 Trash`.

## Next

For you, nearest first:

1. **18. 11. 08:20 — EBC-ST zápočtový test** (30 b, min. 15), Studovna PEF. Follow [[Z01 - Zápočtový test]]; the first thing to secure is normal distribution + interval estimates.
2. **AZD — corrective midterm term** (UIS; ask Třináctý). 40 b, min. 20; without it the course is F.
3. **16. 12. — EBC-MA 2. zápočtová písemka**; okruhy 6–12, start from [[Přehled témat - Makroekonomie 1]].
4. **30. 11.–6. 12.** — seminar discussion of the two reading-week texts; verify the week.
5. **MUNI:** do **15. 11.** vložit návrh titulu recenze (SUSK_01); do **17. 11.** odevzdat rešerši (TIM_BK_003). Do 20. 12. téma práce, do 2. 1. finální recenze. Zkouškové termíny zkontrolovat v prosinci.

For the next session:

1. `git pull --rebase` before reading anything. If it fails with `could not read Username`, the credential is missing — [[Setup]] §6, one snippet.
2. Do the one task you were given. Don't tour the vault to look busy.
3. Overwrite this note — date, commit, what changed, what's next — then commit and push.
