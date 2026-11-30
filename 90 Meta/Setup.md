---
type: note
status: active
created: 2026-10-31
updated: 2026-11-13
lang: en
tags: [meta, setup]
---

# Setup

Fifteen minutes, once. The vault is already populated — this is about making Obsidian behave.

## 1. Open the vault

Obsidian → **Open folder as vault** → pick `school-vault` — on the hub that is `/home/me/Documents/deepseek-harness/default-workspace/school-vault` ([[Setup]] §8).

First launch will show a "trust this vault" prompt; accept it, otherwise plugins and CSS stay off.

## 2. Settings worth changing

Settings (Ctrl + ,) → **Files and links**:

- **Default location for new notes** → *In the folder specified below* → `00 Inbox`
- **Attachment folder path** → `70 Attachments`
- **Automatically update internal links** → **on**. This is the one that keeps the vault from rotting when you rename things.

These are also written into `.obsidian/app.json`, so a fresh install should pick them up. If it doesn't, set them by hand.

## 3. Templates (core plugin, nothing to install)

- **Core plugins → Templates** → enable
- **Template folder location** → `90 Meta/Templates`
- **Date format** → `YYYY-MM-DD`
- Optional: enable **Daily notes**, folder `00 Inbox/Daily`, template `Daily`

Available templates:

| Template | Use for |
|---|---|
| [[Course MOC]] | a new course note |
| [[Semester]] | a new semester dashboard |
| [[Lecture]] | every lecture |
| [[Reading]] | a source you actually read |
| [[Assignment]] | any graded piece of work |
| [[Exam prep]] | building the exam sheet |
| [[Research note]] | one note per source in the thesis |
| [[Supervisor meeting]] | meeting notes |
| [[Weekly review]] | Friday close-out |
| [[Daily]] | daily note |
| [[Email draft]] | reply drafts |
| [[Job application]] | one per job you apply for |
| [[Interview debrief]] | after every interview |

## 4. Dataview — optional

Only if you want automatic tables on [[Home]]. Community plugins → browse → *Dataview* → install → enable. The query is already written in `Home.md`, commented out; uncomment it and delete the manual deadline table.

Worth it? With six courses and one exam period, a manual table is honestly enough. Add Dataview when you have more open assignments than you can hold in your head — not before.

## 5. Working with me

- Point the session workspace at **this folder**, not at the desktop above it, so I can write notes without asking per file.
- I can read public IS pages; I can't log into UIS. See [[Agent brief]].
- **One chat per task, not one chat for the semester.** The phone gives one chat per project, so a chat that never ends is a chat that pays for every earlier turn on every new one. Open a fresh chat when the topic changes; it reads [[Agent brief]] and [[Where we are]] and is caught up in two files. When a session ends, ask for the handoff note to be updated before the last push — that is what makes the next chat cheap.

## 6. Backups

Sync is not backup. A sync system faithfully reproduces a bad edit on every device within seconds.

Git does both jobs here, and in the right order: the commit is the undo button, the push is the copy that leaves the machine.

- **Commit before big edits.** Plain text diffs beautifully and you can see exactly what I changed. `.gitignore` is already here.
- **Dated copies.** Before a large pass, copy the folder to `School Vault 2026-10-31`. Unfashionable, and it works when everything else is broken.

### Git remote — done, 2026-11-02

The vault is a git repo on branch `main`, pushed to the **private** repo [vaultingathlete/school-vault](https://github.com/vaultingathlete/school-vault). Clone it on a new machine with:

```bash
git clone https://github.com/vaultingathlete/school-vault.git "School Vault"
```

Pushing needs a token — never commit one and never paste one into a note. There is **no wrapper script** in this repo (`tools/gh/git.sh` was never committed), so use plain `git`. Where the token comes from depends on the machine: on the **hub** it is `.config-gh/hosts.yml` beside the clone, read by the repo-local `credential.helper` (§8), so the three commands below just work; on a machine with a normal `gh` install it is `~/.config/gh/hosts.yml` behind `~/.git-credentials`:

```bash
git status
git pull --rebase
git push
```

If a machine has no credentials yet it fails with `could not read Username for 'https://github.com'`. On a machine with a system `gh`, register them once, from outside the vault — the token still never enters the vault:

```bash
TOKEN=$(grep -m1 'oauth_token:' ~/.config/gh/hosts.yml | sed 's/.*oauth_token:[[:space:]]*//')
printf 'https://vaultingathlete:%s@github.com\n' "$TOKEN" > ~/.git-credentials
chmod 600 ~/.git-credentials
git config --global credential.helper store
```

On the hub the repo root is `/home/me/Documents/deepseek-harness/default-workspace/school-vault`, not `School Vault` — and the hub needs neither snippet above: its `gh` and its token are already in place (§8).

Tracked: every note and every PDF. Ignored: `.obsidian/workspace.json` (pane layout — it changes on every click and would conflict hourly), `.obsidian/cache`, `.trash/`, anything Syncthing leaves behind (`.stversions/`, `.stfolder/`, `.stignore`) if it ever reappears, and OS cruft. **`70 Attachments` is versioned on purpose** — a backup that skips the PDFs is not a backup, and 38 MB is nothing. Keep the repo private: it holds lecture material and a CV with phone and address.

`pull.rebase` is set to `true` in this clone, so a pull replays your local commits on top of the remote instead of inventing a merge commit. A fresh clone doesn't inherit that — run `git config pull.rebase true` once, or always type `git pull --rebase`.

## 7. Moving the vault between devices — GitHub

Syncthing is retired — **stopped and removed on every device on 2026-11-02.** It could not join this sandbox, and a vault I cannot reach is a vault I cannot work in. So **GitHub is the middleman**: every device keeps a clone, and changes travel as commits.

There is no second transport any more. That matters because a folder Syncthing and git both touch is worse than either — Syncthing copies `.git` while git is writing it, and git then commits whatever conflict files Syncthing invented. Don't re-add a Syncthing folder pointed at this vault.

What was left behind was cleaned up on the same day: the stale `.stfolder` and `.stfolder.removed-20261031-232242` markers and the `.stversions` version cache moved out of the vault to `retired-syncthing/` in the workspace. Nothing was deleted, but none of it is coming back — git history is the version history now. If you ever see a `DO_NOT_DELETE` file or an `~Syncthing~` temp file in here, it came from somewhere else.

### The loop

1. **Pull** — always, before reading or writing. A stale clone means editing a note the other device already replaced.
2. **Work.**
3. **Commit, then push.** A commit is local; only the push exists anywhere else.

```bash
cd /home/me/Documents/deepseek-harness/default-workspace/school-vault
git pull --rebase                 # plain git; credentials come from the repo-local helper
# ... work ...
git add -A
git commit -m "EBC-ST: lecture 3 notes"
git push
```

Small, named commits. When a note goes wrong the commit is what you revert, and "EBC-ST: lecture 3" beats "stuff".

### The phone

Obsidian on Android has no terminal, so pick one:

- **Obsidian Git** (community plugin) — turn off Restricted mode, install it, then *Clone an existing remote repo* with `https://github.com/vaultingathlete/school-vault.git`, branch `main`. The password is a token: make a **fine-grained** token limited to this one repo with *Contents: read and write*. The first clone drags 38 MB of PDFs, so use wi-fi.
  - The plugin stores that token in plain text in `.obsidian/plugins/obsidian-git/data.json`. That path is in `.gitignore` — leave it there, or the token lands in the repo.
  - Turn on *pull on startup*. Auto-commit every 10 minutes is a fair trade: an ugly history beats a morning of typing that only ever existed on one phone.
- **Termux + real git** — `pkg install git`, clone, point Obsidian at the folder. More setup, none of the plugin's quirks.

### Conflicts, now

Git doesn't make `sync-conflict` files; it writes markers into the note itself:

```
<<<<<<< HEAD
your line
=======
the phone's line
>>>>>>> 1a2b3c4 (phone edit)
```

`git status` names the files. Both versions are inside; keep the good lines, delete the three marker lines, then `git add` the file and `git rebase --continue` — or `git commit`, if the pull merged instead of rebasing.

**Never `git push --force`.** It is the one command that silently erases a week of the other device's work, and it will look like it worked.

### Before a batch edit by me

1. I pull first. If the pull conflicts, I stop and show you; I don't pick a winner.
2. I commit in steps while I work, so the diff stays readable.
3. I push when the pass is done. Until then you don't have it.
4. Don't edit on the phone mid-pass — a phone commit during my run becomes a rebase conflict, and I'd rather finish and let you pull.

## 8. The hub — this Linux machine (2026-11-13)

This box is the **main hub**: the clone every other device syncs through, and the machine the assistant works on directly. Two constraints define it.

- **No root.** `sudo` fails with `no_new_privs`, so `apt` and `snap` cannot install anything and there is no system `gh`.
- **The sandbox is the folder above the vault.** The session workspace is `/home/me/Documents/deepseek-harness/default-workspace`; the vault is `school-vault/` inside it. The assistant can only write there without a per-command approval, which is why the clone stays where it is rather than under `~/Documents` as a separate folder.

| Thing | Where |
|---|---|
| Vault clone | `/home/me/Documents/deepseek-harness/default-workspace/school-vault` |
| `gh` CLI, no root | `.tools/gh_2.104.0_linux_amd64/bin/gh` |
| Token (0600) | `.config-gh/hosts.yml`, scopes `repo` + `read:org` |
| git credential helper | `.tools/gh-credential.sh`, set locally in the clone's `.git/config` |
| Login helper, if ever needed again | `.tools/gh-device-login.sh` — device-code flow, works without a TTY |
| `pnpm` for plugin installs | `.tools/pnpm/node_modules/.bin/pnpm` (12.18.0), named by `plugin-manager.pnpmCommand` in the web profile patch |
| `pandoc` 3.14 | `.tools/bin/pandoc` — Markdown ↔ DOCX/PPTX, `--citeproc` |
| Python venv | `.venv/bin/python` — pip 26.3, `python-docx`, `openpyxl`, `pypdf`; the system `python3` has **no pip** |
| Zotero | `~/.local/opt/zotero`, launcher `~/.local/bin/zotero`, app-grid entry |
| Claude Code / Codex subagents | Installed but **disabled** — each needs a paid plan (Claude Pro/Max or ChatGPT Plus/Pro). CLIs stay at `.tools/claude-code` and `.tools/codex`; enable the bundle, then `claude auth login` / `codex login`, credentials land in `~/.claude` / `~/.codex`|
| IS materiály — MENDELU | `node .tools/is-scrape.mjs --write` — dokumenty z dok_serveru do `70 Attachments/<KÓD>/`; hash dedupe, přeskakuje HTML, 1,2 s mezi requesty |
| IS materiály — MUNI | `node .tools/muni-scrape.mjs --is muni --write` — projde `dok/rfmgr` stromy všech předmětů z `student/studijni_materialy`, stáhne do `70 Attachments/<KÓD>/`, retry na ECONNRESET, hash dedupe |
| IS relace (čtení) | Dvě nezávislé sessiony: `.secrets/is-state.json` (MENDELU) a `.secrets/is-muni-state.json` (MUNI), obě 0600. Vznikají `node .tools/is-login.mjs [--is muni]`; fetche `node .tools/is-get.mjs <url> [--is muni]` a `node .tools/is-map.mjs <url…> [--is muni]`; allowlist je vázaný na host, GET, 1,2 s mezi requesty |
| Google kalendář | `School – DSH` a `DSH – fokus` (kalendáře vytvořené aplikací), zdroj dat `90 Meta/Kalendář.yaml`; sync `node .tools/gcal-sync.mjs` a `node .tools/gcal-focus-sync.mjs`; reminder overrides přímo v API. Health check: `node .tools/gcal-health.mjs` (denní přehled varuje, když token vyprší). |
| Phone calendar | `90 Meta/school-calendar.ics` (termíny, VALARM upozornění) a `90 Meta/focus-calendar.ics` (fokus 17:00, shutdown 21:30, týdenní reset); import do telefonu jako dva kalendáře. Návod: [[Phone calendar]]. |
| Google OAuth | `.secrets/google-client.json` (client id/secret) + `.secrets/google-token.json` (refresh token, 0600); scopes: `calendar.app.created`, `calendar.events.owned.readonly`, `calendar.calendarlist.readonly` |
| Termíny (deadliny) | `90 Meta/Termíny.yaml` je jediný zdroj; `python3 "90 Meta/tools/deadlines.py"` přepíše bloky v [[Home]] a v [[S3 - ZS 2026-27]]; `--check` nic nezapíše a skončí 1, když je blok zastaralý |
| Denní přehled | `90 Meta/tools/brief.py` vykreslí `Dnes.md` + `90 Meta/calendar/<datum>/`; `90 Meta/tools/dnes.py` ho doručí (pull, commit, push, Telegram). Spouští `school-dnes.timer` v 07:00 — `systemctl --user list-timers school-dnes.timer`; `Persistent=true` dohoní běh zmeškaný při vypnutém stroji |
| Follow-upy | `80 Career/Pipeline.yaml` je jediný zdroj přihlášek. `python3 "90 Meta/tools/followups.py"` vypíše tabulku; `--render` přepíše blok v `80 Career/Applications.md`; `--check` ověří, že blok odpovídá YAML; `--lines` dodá řádky do `brief.py`. Otevřený záznam musí mít `due` a `next_action` |
| Health | `python3 "90 Meta/tools/health.py" [--full|--json]` zkontroluje Python, Node, git, pandoc, LibreOffice, pdftotext, Google (Calendar + Gmail), Telegram, GitHub, IS MENDELU/MUNI a emailové sessiony. Brief ukazuje jen problémy; `--full` vypíše vše. |
| Job radar | `python3 "90 Meta/tools/jobsearch.py"` přečte `90 Meta/Job search sources.yaml`, stáhne veřejné stránky jobs.cz (`/prace/`) a prace.cz (`/nabidky/`), dodrží robots.txt a zapíše nové inzeráty do `80 Career/Job radar.md`; viděné drží `90 Meta/job-radar-seen.json`. `--dry` nic nezapíše, `--json` je strojový výstup. Nikdy se nepřihlašuje ani neodesílá. |
| Job search | Playbook je `90 Meta/Job search playbook.md`; skill `~/.dsh/skills/job-search/SKILL.md` se načte jako `/job-search`. Inzerát nejdřív projde `python3 "90 Meta/tools/jobpost.py" --in <soubor> --out <soubor> --json`. Výstup je pack v `80 Career/Applications/<firma>_<role>/`; `Pipeline.yaml` zůstává jediný tracker. Nikdy neodesílá žádost. |
| Dashboard | `python3 "90 Meta/tools/dashboard.py" [--open]` — jedna stránka `school-dashboard.html` vedle vaultu: co potřebuje tebe, 7 dní, 30 dní, další krok. Čte `Termíny.yaml` + stavové noty; output není v gitu. `--serve` (port 8765) renderuje při každém requestu a stránka se sama obnoví po 60 s, takže otevřený tab je vždy aktuální |

**Reading PDFs:** use `pdftotext -layout` (poppler 26.01), not the old JS inflater — and normalize to NFC before searching Czech text, because the output is decomposed. `soffice --headless -env:UserInstallation=file://<writable dir> --convert-to pdf` handles docx/pptx; the `-env:` flag is required because the sandbox's `$HOME` is read-only for it.

These paths are siblings of the vault inside the workspace, not inside the repo, so the token can never be committed by accident.

**Kept on disk on purpose (2026-11-13):** the two disabled subagent CLIs, `.tools/claude-code` (679 MB) and `.tools/codex` (404 MB) — 1.06 GB together. Both bundles are off because they need a paid plan, but the CLIs stay so that a plan needs only a login, not a reinstall. They are safe to delete at any time (`rm -rf .tools/claude-code .tools/codex`); the DSH plugins ship their own binaries, and reinstalling the CLIs takes about 20 seconds.

**Kalendář (2026-11-13):** jediný zdroj dat je `90 Meta/Kalendář.yaml`; z něj se generuje `school-calendar.ics` (import do telefonu, funguje bez přihlášení) a `school-calendar.json` (pro Google sync). Skript zapisuje **jen** do kalendáře `School – DSH`, který si sám vytvořil — osobních událostí se nedotkne, protože scope `calendar.app.created` nic jiného neumí. Obnovení: `node .tools/gcal-sync.mjs`. Když refresh token vyprší (v režimu Testing 7 dní) nebo vrátí `invalid_grant`: `node .tools/gcal-auth.mjs` a znovu schválit. Odvolání: <https://myaccount.google.com/permissions> nebo smazat `.secrets/google-token.json`. If the login ever breaks: delete `.config-gh/hosts.yml`, run `.tools/gh-device-login.sh`, enter its code at `github.com/login/device`, then `git pull` — the helper picks up the new token with no git config change.

**Termíny vs. kalendář (2026-11-14):** `Termíny.yaml` drží **všechny** termíny předmětů, včetně neregistrovaných a orientačních („v 10.–12. týdnu"). `Kalendář.yaml` drží jen to, na co je přihláška v UIS, protože z něj jde ICS a Google. Když přibude registrace, patří do obou: termín do `Termíny.yaml`, přihlášený slot do `Kalendář.yaml`. Renderer nikdy nemaže řádky, jen přepíše blok — a co není v YAML, v tabulce není.

Obsidian on the hub is expected to be an **AppImage** (root-only installs are impossible here); open the clone folder directly as the vault. The phone keeps Obsidian Git and its own fine-grained token — nothing about the hub changes the phone loop.
