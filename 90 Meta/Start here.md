---
type: note
status: active
created: 2026-11-02
updated: 2026-11-13
lang: en
tags: [meta, start]
---

# Start here

The first message of a new chat. Copy one block below into the harness, fill in the task, send it. The vault already holds the rest — [[Agent brief]] is the contract, [[Where we are]] is the cross-cutting state, [[Lessons]] is what already went wrong — so a cold session needs nothing from you but the task.

## The one to use

```
Vault: vaultingathlete/school-vault in /home/me/Documents/deepseek-harness/default-workspace/school-vault (already cloned on the hub; clone in if empty; plain git, no wrapper).
1. git pull --rebase — on conflict stop and show me the markers.
2. Read 90 Meta/Agent brief.md, 90 Meta/Where we are.md, 90 Meta/Lessons.md §Standing, then the Where we are - <Area>.md for this task. Nothing else.
3. Task: <one sentence>
4. End: overwrite that area state, append to 90 Meta/Lessons.md only if something broke, commit in named steps, push.
```

Line 3 is the only part that changes. For example:

`Task: EBC-MA — build a prep note for the 9.–15. 11. written test from the syllabus and lecture PDFs.`

## When the task isn't decided yet

```
school-vault in /home/me/Documents/deepseek-harness/default-workspace/school-vault (clone if empty). git pull --rebase, read 90 Meta/Agent brief.md
and 90 Meta/Where we are.md, stop there. Give me the top "Next" item and your first step;
wait for my go-ahead before editing.
```

Cold, cheap, and it ends with a decision instead of a tour of the vault.

## Laziest workable version

```
school-vault: pull, read 90 Meta/Agent brief.md + Where we are + Lessons §Standing + the area state, then <task>. Push when done.
```

Three lines is the floor. "Pull" and "brief + Where we are + Lessons" are the things a cold agent cannot infer; without a task it will wander to look busy, which [[Agent brief]] §Sessions forbids.

## Why the boilerplate exists

Every turn re-sends the whole chat, so a long session is expensive and dragged down by old context. The vault is the memory instead: pull, read three notes and one area state, do one task, rewrite that state, push. A new chat is cheaper than continuing an old one — and nothing is lost, because `95 Chats` already mirrors the transcripts.

## Two traps this note prevents

- ~~`tools/gh/git.sh pull`~~ — that script was never committed. Plain `git` works; on the hub the token is `.config-gh/hosts.yml` beside the clone ([[Setup]] §8), on other machines `~/.config/gh/hosts.yml` behind `~/.git-credentials`. Fix on the spot: [[Setup]] §6.
- **A hard-coded commit hash** in [[Where we are]] goes stale the moment it is pushed — a note that describes state must be checkable, not remembered. Cross-check `git log --oneline -1` and `git status` instead.
