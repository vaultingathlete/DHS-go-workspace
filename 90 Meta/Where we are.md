---
type: note
status: active
created: 2026-11-02
updated: 2026-11-02
lang: en
tags: [meta, state]
---

# Where we are

One screen, overwritten at the end of every session. A new chat reads [[Agent brief]], then this, then stops reading. That is the entire memory — everything else is in the vault, and the vault is the thing that survives. [[Start here]] holds the paste-ready first message.

**Rewritten:** 2026-11-02 · `main` pushed · working tree clean — verify with `git log --oneline -1`: the top commit is this note's own rewrite.

## Settled — don't reopen

- Sync is **git over the private repo** `vaultingathlete/school-vault`. Syncthing is retired on every device; no second transport.
- **Plain `git`, no wrapper.** `tools/gh/git.sh` does not exist and never did; the token lives in `~/.config/gh/hosts.yml` and git reads it via `~/.git-credentials`. Recovery snippet is in [[Setup]] §6.
- `70 Attachments` is versioned on purpose. 38 MB of PDFs is a backup; excluding them is not.
- Semester is **S3 ZS 2026-27**: six courses, 30 credits, no zápočet, all six end in `zk`.
- Vault is plain markdown. No Obsidian Sync, no subscriptions — see [[Cost plan]].

## Open

- **Phone clone:** status unknown from here. If Obsidian Git isn't set up, the steps are in [[Setup]] §7.
- **13 credits above the plan:** `Ověř v UIS` — which courses fill them. Not urgent, but don't leave it to S6.
- Nothing is half-finished in the files. No uncommitted work, no note mid-rewrite.

## Next

For you, nearest first (from [[Home]]):

1. 2.–8. 11. — reading week, EBC-MA autocorrection test in UIS.
2. 9.–15. 11. — EBC-MA first written test.
3. 16.–22. 11. — EBC-ST zápočtový test (30 b, min. 15).

For the next session:

1. `git pull --rebase` before reading anything. If it fails with `could not read Username`, the credential is missing — [[Setup]] §6, one snippet.
2. Do the one task you were given. Don't tour the vault to look busy.
3. Overwrite this note — date, commit, what changed, what's next — then commit and push.
