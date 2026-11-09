---
type: note
status: active
created: 2026-11-02
updated: 2026-11-09
lang: en
tags: [meta, state]
---

# Where we are

One screen, overwritten at the end of every session. A new chat reads [[Agent brief]], then this, then stops reading. That is the entire memory — everything else is in the vault, and the vault is the thing that survives. [[Start here]] holds the paste-ready first message.

**Rewritten:** 2026-11-09 (third pass, 14:50) · `main` pushed · the top `EBC-MA:` commit is the full formula sheet; above it, `Meta:` is this note.

## Settled — don't reopen

- Sync is **git over the private repo** `vaultingathlete/school-vault`. Syncthing is retired on every device; no second transport.
- **Plain `git`, no wrapper.** `tools/gh/git.sh` does not exist and never did; the token lives in `~/.config/gh/hosts.yml` and git reads it via `~/.git-credentials`. Recovery snippet is in [[Setup]] §6.
- `70 Attachments` is versioned on purpose. 38 MB of PDFs is a backup; excluding them is not.
- Semester is **S3 ZS 2026-27**: six courses, 30 credits, no zápočet, all six end in `zk`.
- Vault is plain markdown. No Obsidian Sync, no subscriptions — see [[Cost plan]].
- **Reading week (2.–8. 11.) is over.** Week 8 started Monday 9. 11.; the `Trh práce` lecture is Wed 11. 11.
- **MA tests happen in the seminar you're enrolled in**, i.e. **Monday 15.00, Q44, Náplava** — not on the lecture date. Both the semester note and the plan said `11. 11.` and were corrected this pass.

## Done this pass

- **New note [[Vzorce - Makroekonomie 1]]** — the whole course in one reference table, topic by topic (measurement, AS-AD and multipliers, fiscal, money/banks/inflation, labour/Phillips/Okun, growth, open economy, Taylor). Every row is *formula → meaning → trap*, plus a "co se plete nejvíc" list and seven quick numeric checks.
- Written **12 minutes before the 15.00 test**, so the chat reply put the highest-yield formulas first and told him not to read the note now; the note is for the 2nd test and the e-test.
- **Caveat, same as last pass:** no `pdftotext` and no Python in this environment, so the sheet is standard macro for the syllabus topics, not a transcription of the slides. Notation may differ on the lecture — the note says so at the top.
- Linked from [[EBC-MA]] → Materiály → Vlastní.

## Earlier pass (2026-11-09, 14:45 — 20 minutes before the test)

- **New note [[Písemka 1 - patnáctiminutový drill]]** — written 20 minutes before the 15.00 test, so it is a cram sheet, not a chapter: formulas for GDP/real/deflator, AS-AD shifts and gaps, `MB = C + R`, `m = (1+cr)/(cr+rr)`, money-market equilibrium, `%ΔM + %Δv ≈ %ΔP + %ΔY`, plus the five traps that decide points (import nets out, transfers aren't `G`, second-hand only the commission, `MB ≠ C + D`, supply shock moves Y and P opposite ways).
- Grounded in the C02–C05 checklist in [[Reading week - co umět]]; linked from [[EBC-MA]] → Cvičení a úkoly.
- **Caveat recorded honestly:** the seminar PDFs have no extractable text in this environment (no `pdftotext`), so the sheet is standard macro for those four topics, not a transcription of the actual exercise sheets. The formulas are the ones in [[MA - P04 - Peníze a inflace.pdf]]; if the seminar used different notation, the note is where it will show.
- No test content was invented and no citation was fabricated; the sources are the PDFs already linked.

## Earlier pass (2026-11-09, morning)

- **New note [[Reading week - co umět]].** Answers "what should I know from reading week" — and splits it correctly: the autocorrection test feeds the **9. 11. written test**, the two articles feed the **seminar in week 11**, and the articles are *not* test material (the zápočet tests examples from the seminars, per [[MA - A - Požadavky na ukončení.pdf]]).
- Content of that note: the two-way distinction as a table; both readings mapped to the nine questions from [[MA - A - Reading week.pdf]] with where in the text each answer sits; the `W/P = MPL` bridge from [[MA - P05 - Hospodářská politika.pdf]] flagged as **our interpretation, not the article's**; and an "umět bez papíru" checklist covering C02–C05.
- Both sources were fetched and read in full (ČNB čnBlog, Noema), so the answers are grounded in the actual text, not inferred from the question wording.
- [[EBC-MA]] links the note under Cvičení a úkoly; [[Reading week plan]] links it too.
- **Date fix:** `11. 11.` → Monday seminar `9. 11.` in [[Reading week plan]] and in [[S3 - ZS 2026-27]] → Průběžné hodnocení.
- Flag left in the note: the reading-week PDF says the texts are discussed in **week 11**, but the harmonogram puts *Monetární politika* there — Reading 1 (money) fits, Reading 2 (labour) fits week 9. Unresolved on purpose; ask the teacher.

## Open

- **Unread autocorrection result.** The UIS test is diagnostic and self-scoring; whatever it showed was not recorded here. If it exposed gaps, add them to [[Reading week - co umět]].
- **Week-11 seminar text prep** — the nine questions are summarised, not answered. He answers them himself; that is the assignment.
- **PDF not exported** for [[CV - Populo]]. No PDF tool in this environment; text is ready.
- **Pick 2–3 subjects** in [[CV - Populo]] before sending.
- LinkedIn profile still missing — [[CV]] → Co ještě chybí.
- Phone clone: status unknown from here; steps in [[Setup]] §7.
- **13 credits above the plan:** `Ověř v UIS`.
- Nothing half-finished in the files. No uncommitted work, no note mid-rewrite.

## Next

For you, nearest first (from [[Home]]):

1. **Today, 15.00, Q44** — EBC-MA 1. zápočtová písemka. Cram sheet: [[Písemka 1 - patnáctiminutový drill]]. After it: note what actually came up, it feeds the 2. písemka. Formula reference for everything else: [[Vzorce - Makroekonomie 1]].
2. 16.–22. 11. — EBC-ST zápočtový test (30 b, min. 15), sign up in UIS. **This is the next prep target** — say the word and it gets the same treatment.
3. 30. 11.–6. 12. — seminar discussion of the two reading-week texts (verify the week with the teacher).
4. 16. 12. — EBC-MA 2. zápočtová písemka.

For the next session:

1. `git pull --rebase` before reading anything. If it fails with `could not read Username`, the credential is missing — [[Setup]] §6, one snippet.
2. Do the one task you were given. Don't tour the vault to look busy.
3. Overwrite this note — date, commit, what changed, what's next — then commit and push.
