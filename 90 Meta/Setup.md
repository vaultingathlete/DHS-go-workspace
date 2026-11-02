---
type: note
status: active
created: 2026-10-31
updated: 2026-11-02
lang: en
tags: [meta, setup]
---

# Setup

Fifteen minutes, once. The vault is already populated — this is about making Obsidian behave.

## 1. Open the vault

Obsidian → **Open folder as vault** → pick `School Vault`.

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

## 6. Backups

Sync is not backup. A sync system faithfully reproduces a bad edit on every device within seconds.

- **Git.** `git init` in the vault root, commit before big edits. Plain text diffs beautifully and you can see exactly what I changed. `.gitignore` is already here.
- **Dated copies.** Before a large pass, copy the folder to `School Vault 2026-10-31`. Unfashionable, and it works when everything else is broken.

### Git remote — done, 2026-11-02

The vault is a git repo on branch `main`, pushed to the **private** repo [vaultingathlete/school-vault](https://github.com/vaultingathlete/school-vault). Clone it on a new machine with:

```bash
git clone https://github.com/vaultingathlete/school-vault.git "School Vault"
```

Pushing needs a token — never commit one and never paste one into a note. In a session with the harness, the credential helper reads it from `~/.config/gh/hosts.yml`:

```bash
git -c credential.helper=/workspace/obsidian-vault/tools/gh/git-cred.sh push
```

Tracked: everything except `.stversions/`, `.stfolder.removed-*/` and `.obsidian/workspace-mobile.json`. **`70 Attachments` is versioned on purpose** — a backup that skips the PDFs is not a backup, and 38 MB is nothing. Keep the repo private: it holds lecture material and a CV with phone and address.

## 7. Sync (Android + Windows)

Two systems work; run exactly one. Never enable two on the same vault — that corrupts `.obsidian/` in ways that look like the app is broken.

### Syncthing — recommended, free, local

**Windows**

1. Install Syncthing (or the Tray version) and open `http://127.0.0.1:8384`.
2. **Add Folder** → path = this vault → Folder ID `school-vault` → *Sharing* → tick the phone once paired.
3. Folder → **Options → File Versioning** → *Simple File Versioning* → keep **10** versions, cleanout **30** days. This is your undo button.
4. Folder → **Advanced → Rescan Interval** → 60 seconds.

**Android**

1. Install **Syncthing-Fork** (the original Android app is retired).
2. Add the PC by device ID, accept the shared folder.
3. Point it at a path Obsidian can read, e.g. `Documents/Obsidian/School Vault`.
4. **Critical:** Android → Settings → Apps → Syncthing-Fork → Battery → **Unrestricted**. Otherwise sync sleeps with the screen off and you'll think it's broken.
5. Enable *Run as foreground service* and *Start on boot*.

**Verify before trusting it:** edit a note on the phone, wait for *Up to Date* on both sides, open it on the PC. If that works, it works.

The `.stignore` in the root excludes `workspace.json` and friends. Don't delete it — without it, every pane you drag manufactures a conflict file.

### Conflict files, by name

| System | Filename |
|---|---|
| Syncthing | `Note.sync-conflict-20261031-201500-ABCDEFG.md` |
| Obsidian Sync | `Note (sync-conflict).md` |
| OneDrive | `Note-DESKTOP-XXXX.md` |
| Dropbox | `Note (conflicted copy).md` |

Resolution: open both, keep the good sentences, delete the loser.

### Before a batch edit by me

1. Phone: confirm the folder says **Up to Date**.
2. I make a backup.
3. I work — you don't edit on the phone mid-pass.
4. Both sides *Up to Date* again, then check the diff on the device I didn't touch.
