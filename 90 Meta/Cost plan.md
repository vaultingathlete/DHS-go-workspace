---
type: note
status: active
created: 2026-10-31
tags: [meta, budget]
---

# Cost plan

The rule for this vault: **no recurring subscriptions.** Everything below is either free or metered at amounts too small to notice.

## The stack

| Piece | Choice | Cost |
|---|---|---|
| Obsidian | personal use | free |
| Core plugins (Templates, Daily notes) | built in | free |
| Dataview (optional) | community plugin | free |
| Sync, PC ↔ Android | git over GitHub, private repo | free |
| Version history | git history on GitHub | free |
| Backup | the same repo, plus dated folder copies | free |
| Office files | LibreOffice, or school-provided M365 | free |
| Model | DeepSeek Flash, pay-as-you-go | ~$1/month, see below |
| Local model (optional) | 8B Q4 on the 3050 | $0 tokens |

## What the model actually costs

Flash rates: $0.15 per million input tokens (cache miss), $0.003 cached, $0.60 per million output — and **half of that off-peak**. Off-peak is everything outside 01:00–04:00 and 06:00–10:00 UTC on weekdays.

A realistic heavy month for coursework — 30 sessions, each with ~100K tokens of context and a few thousand words out — lands around **$1–2**, often under a dollar because repeated context is cached at 1/50th the price.

For comparison: a $20/month AI subscription is **$240/year**, or roughly a decade of this usage pattern.

## Why the long chat is the thing to avoid

A chat re-sends its whole history on every turn. Caching makes that prefix cheap — a 200K-token session costs fractions of a cent per turn once cached — so the money is not really the argument. The argument is what a long chat does to the work:

- **Compaction is silent.** When the context fills, older turns are summarised or dropped. A decision you made in turn 5 ("don't track the PDFs", "the thesis topic is X") can vanish without a warning, and I'll confidently do the opposite.
- **Irrelevant turns tax every answer.** An hour of arguing about Syncthing sits in front of the statistics question.
- **The chat is not portable.** It lives in the harness, on one device's session. The vault lives in git.

So: one task per chat, fresh chat when the topic changes, and a handoff note ([[Where we are]]) written before the last push. Two files to read at the start beats a thousand turns of history.

## The only real friction

Top-ups have a minimum, and it may be larger than a month's usage. That's a cash-flow annoyance, not a spending problem. Check the current minimum before assuming you can add $1.

## Free upgrades worth claiming

- **School M365 / Google Workspace** — most universities provide Office free. Check before buying anything.
- **GitHub Student Developer Pack** — free while enrolled, and it bundles cloud credits and AI coding tools that would otherwise be subscriptions.
- **Azure for Students** — free credit, no card required. This is the honest way to rent a 24 GB GPU for an afternoon and test a 30B model without buying hardware.
- **DeepSeek promotional balance** — check the platform's balance page; granted credit is spent before your own.

## Do not buy

- Obsidian Sync (~$2.50/month even with the 40% student discount) — a private GitHub repo does the job, and it versions the PDFs too.
- Cloud storage — the vault is a few megabytes of text.
- A new GPU for this. The 3050 runs an 8B model, and the API costs less per year than a graphics card costs per hour of ownership.
- Grammar tools by subscription. I do that pass for free.

## The rule

If a suggestion in this vault starts with "just pay for...", check this note first. There is almost always a free path, and the free path is usually the one you understand better.
