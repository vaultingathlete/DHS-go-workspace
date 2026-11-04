---
type: note
status: active
created: 2026-11-02
updated: 2026-11-04
lang: en
tags: [meta, state]
---

# Where we are

One screen, overwritten at the end of every session. A new chat reads [[Agent brief]], then this, then stops reading. That is the entire memory — everything else is in the vault, and the vault is the thing that survives. [[Start here]] holds the paste-ready first message.

**Rewritten:** 2026-11-04 · `main` pushed · working tree clean — verify with `git log --oneline -1`: the top commit is this note's own rewrite, and the three `Career:` commits below it are this pass.

## Settled — don't reopen

- Sync is **git over the private repo** `vaultingathlete/school-vault`. Syncthing is retired on every device; no second transport.
- **Plain `git`, no wrapper.** `tools/gh/git.sh` does not exist and never did; the token lives in `~/.config/gh/hosts.yml` and git reads it via `~/.git-credentials`. Recovery snippet is in [[Setup]] §6.
- `70 Attachments` is versioned on purpose. 38 MB of PDFs is a backup; excluding them is not.
- Semester is **S3 ZS 2026-27**: six courses, 30 credits, no zápočet, all six end in `zk`.
- Vault is plain markdown. No Obsidian Sync, no subscriptions — see [[Cost plan]].

## Done this pass

- **CV for Škola Populo.** New note [[CV - Populo]] — lektor doučování, Brno, one page, Czech. Built from [[CV]]: education first (maturita is the only hard requirement), a table of subjects he can honestly teach, and the three jobs that show people work (Popeyes, Roadsurfer, Compass). CNC, warehouse and machine-setting cuts are listed with the reason.
- **Assumption:** "work in Populo" was read as **lektor**, not the central team. Central team sits in Olomouc and is full-time; make the second version only if he asks.
- [[CV]] now links the variant and lists it under Verze; `CV - backup.md` keeps the pre-edit copy. Fixed a stray fifth column in the Verze table while there.
- No application was sent or logged — this pass only produced the text.

## Open

- **PDF not exported.** There is no PDF tool in this environment. The text is ready; export to `CV - Petr Kalat.pdf` (rules in [[CV]]).
- **Pick 2–3 subjects.** [[CV - Populo]] offers six; he should cut to the ones he actually wants to teach before sending, so it doesn't read as "anything".
- LinkedIn profile still missing — [[CV]] → Co ještě chybí.
- Phone clone: status unknown from here; steps in [[Setup]] §7.
- **13 credits above the plan:** `Ověř v UIS`. Not urgent, but don't leave it to S6.
- Nothing half-finished in the files. No uncommitted work, no note mid-rewrite.

## Next

For you, nearest first (from [[Home]]):

1. 2.–8. 11. — reading week, EBC-MA autocorrection test in UIS.
2. 9.–15. 11. — EBC-MA first written test.
3. 16.–22. 11. — EBC-ST zápočtový test (30 b, min. 15).

For the next session:

1. `git pull --rebase` before reading anything. If it fails with `could not read Username`, the credential is missing — [[Setup]] §6, one snippet.
2. Do the one task you were given. Don't tour the vault to look busy.
3. Overwrite this note — date, commit, what changed, what's next — then commit and push.
