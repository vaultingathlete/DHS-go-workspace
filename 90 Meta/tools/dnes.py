#!/usr/bin/env python3
"""Denní přehled bez modelu: `90 Meta/Dnes.md` z `Termíny.yaml` a stavových not.

    python3 "90 Meta/tools/dnes.py"          # přehled, commit, push, Telegram
    python3 "90 Meta/tools/dnes.py" --dry    # jen vypíše, co by udělal

Navrženo pro spouštění z timeru (systemd/cron), ne z chatu: nespoléhá na to,
že běží GUI harnessu, a nikdy necommituje cizí rozdělanou práci.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import date, timedelta
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover
    sys.exit("Chybí PyYAML: python3 -m pip install pyyaml")

TOOLS = Path(__file__).resolve().parent
VAULT = TOOLS.parents[1]
sys.path.insert(0, str(TOOLS))

import dashboard as dash  # noqa: E402  — sdílená pravidla (overdue, labely, parsování not)

SOURCE = VAULT / "90 Meta" / "Termíny.yaml"
NOTE = VAULT / "90 Meta" / "Dnes.md"
RENDERED = [VAULT / "10 Semesters" / "S3 - ZS 2026-27.md", VAULT / "Home.md"]

CREDENTIALS = Path.home() / ".dsh" / ".credentials.yaml"
TOPIC_CACHE = VAULT.parent / ".tools" / "cache" / "dnes-topic.json"
TELEGRAM_CHAT = -1004396870904
TOPIC_NAME = "Denní přehled"

CURATED = [VAULT / "20 Courses" / "Where we are - Courses.md",
           VAULT / "30 Writing" / "Where we are - Writing.md",
           VAULT / "40 Research" / "Where we are - Research.md",
           VAULT / "80 Career" / "Where we are - Career.md"]


# ---------------------------------------------------------------- helpers

def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(args, cwd=VAULT, text=True, capture_output=True, timeout=120)


def plain(text: str) -> str:
    """Telegram posíláme bez parse_mode — markdown by se zobrazil jako hvězdičky."""
    text = re.sub(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    if len(text) > 130:
        text = text[:130].rsplit(" ", 1)[0].rstrip(",;") + "…"
    return text


def md(text: str) -> str:
    """Zkrátí a uklidí text pro jednu řádku přehledu."""
    text = re.sub(r"\s+", " ", text).strip()
    return text


def event_line(event: dict, today: date, with_delta: bool = False) -> str:
    code = event.get("course") or event.get("semester") or "—"
    tail = ""
    if with_delta:
        tail = f" ({dash.day_delta(dash.as_date(event['date']), today)})"
    return f"- **{code}** — {md(str(event['what']))}{tail}"


def build_note(today: date, sync_error: str | None) -> tuple[str, str]:
    data = yaml.safe_load(SOURCE.read_text(encoding="utf-8")) or {}
    events = data.get("events") or []
    states = [dash.parse_state(p) for p in CURATED if p.exists()]

    # --- Hoří: propadlé s nedokončeným stavem, neoznačené z posledních 7 dní, čekání
    past = [e for e in events if dash.as_date(e.get("date_end") or e["date"]) < today
            and not dash.is_done(e)]
    overdue = [e for e in past if e.get("status")]
    unmarked = [e for e in past if not e.get("status")
                and (today - dash.as_date(e.get("date_end") or e["date"])).days <= 7]
    overdue.sort(key=lambda e: dash.as_date(e.get("date_end") or e["date"]))
    unmarked.sort(key=lambda e: dash.as_date(e.get("date_end") or e["date"]), reverse=True)

    hot: list[str] = []
    covered: set[str] = set()

    def short(code: str) -> str:
        return str(code).replace("EBC-", "").replace("EBA-", "").strip().upper()

    for e in overdue:
        covered.add(short(e.get("course") or ""))
        hot.append(event_line(e, today) + f" — `{md(str(e['status']))}`")
    for e in unmarked:
        covered.add(short(e.get("course") or ""))
        hot.append(event_line(e, today) + " — `neoznačeno — ověřit`")
    for s in states:
        for w in s["waiting"]:
            if re.match(r"^nic\b", w, re.I):
                continue
            lead = re.match(r"^\*\*([^*]+)\*\*", w)
            if lead and short(lead.group(1)) in covered:
                continue  # stejný předmět už nahoře jako propadlý termín
            hot.append(f"- {md(w)}")

    # --- Dnes a zítra / Týden
    horizon = [e for e in events if not dash.is_done(e)
               and dash.as_date(e.get("date_end") or e["date"]) >= today]
    horizon.sort(key=lambda e: (dash.as_date(e["date"]), dash.as_date(e.get("date_end") or e["date"])))

    today2 = [e for e in horizon if (dash.as_date(e["date"]) - today).days <= 2]
    week = [e for e in horizon if 2 < (dash.as_date(e["date"]) - today).days <= 7]

    def calendar_line(e: dict) -> str:
        return f"- **{dash.range_label(e)}** {md(str(e['what']))}"

    next_step = []
    for s in states:
        if s["next"]:
            label = dash.AREA_LABELS.get(s["area"], s["area"])
            next_step.append(f"- **{label}:** {md(s['next'])}")

    day_short = ["po", "út", "st", "čt", "pá", "so", "ne"][today.weekday()]
    lines = [
        "---",
        "type: note",
        "status: active",
        "created: 2026-11-14",
        f"updated: {today.isoformat()}",
        "lang: cs",
        "tags: [meta, daily]",
        "---",
        "",
        f"# Dnes — {day_short} {today.day}. {today.month}.",
        "",
        "## Hoří",
        "",
        *([*hot[:5]] or ["Nic."]),
        "",
        "## Dnes a zítra",
        "",
        *([calendar_line(e) for e in today2] or ["Nic."]),
        "",
        "## Týden",
        "",
        *([calendar_line(e) for e in week] or ["Nic."]),
        "",
        "## Další krok",
        "",
        *(next_step or ["Nic."]),
        "",
    ]
    if sync_error:
        lines += [f"## Rutina — {today.day}. {today.month}. selhal sync", "",
                  f"- {md(sync_error)}", ""]
    lines.append("<!-- Přepisuje denní rutina každé ráno kolem 07:00. Neupravuj ručně — "
                 "změny patří do Termíny.yaml nebo do stavových not. -->")

    # --- Telegram: kratší verze
    top = [h for h in hot[:4]]
    tg = [f"Dnes — {day_short} {today.day}. {today.month}.", ""]
    if top:
        tg += ["Hoří:"] + ["• " + plain(h[2:]) for h in top] + [""]
    if today2:
        tg += ["Nejbližší:"] + ["• " + plain(calendar_line(e)[2:]) for e in today2] + [""]
    if week:
        tg += ["Týden:"] + ["• " + plain(calendar_line(e)[2:]) for e in week[:3]] + [""]
    if sync_error:
        tg += ["⚠ sync selhal — přehled je lokální", ""]
    note = "\n".join(lines) + "\n"
    return note, "\n".join(tg).strip()


# ---------------------------------------------------------------- telegram

def bot_token() -> str | None:
    try:
        data = yaml.safe_load(CREDENTIALS.read_text(encoding="utf-8")) or {}
    except OSError:
        return None
    token = (data.get("refs") or {}).get("TELEGRAM_BOT_TOKEN")
    return str(token) if token else None


def telegram_call(token: str, method: str, payload: dict) -> dict:
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/{method}",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.loads(response.read())


def topic_thread_id(token: str) -> int | None:
    if TOPIC_CACHE.exists():
        try:
            return int(json.loads(TOPIC_CACHE.read_text())["threadId"])
        except (ValueError, KeyError, json.JSONDecodeError):
            pass
    try:
        created = telegram_call(token, "createForumTopic", {"chat_id": TELEGRAM_CHAT, "name": TOPIC_NAME})
        thread_id = created.get("result", {}).get("message_thread_id")
        if isinstance(thread_id, int):
            TOPIC_CACHE.parent.mkdir(parents=True, exist_ok=True)
            TOPIC_CACHE.write_text(json.dumps({"threadId": thread_id, "name": TOPIC_NAME}))
            return thread_id
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError) as error:
        print(f"telegram: topic se nepovedlo založit: {error}", file=sys.stderr)
    return None


def send_telegram(text: str) -> str | None:
    """Pošle přehled; vrátí chybovou zprávu, nebo None."""
    token = bot_token()
    if not token:
        return "Telegram: token nenalezen v ~/.dsh/.credentials.yaml"
    thread_id = topic_thread_id(token)
    if thread_id is None:
        return f'Telegram: topic "{TOPIC_NAME}" chybí'
    payload = {"chat_id": TELEGRAM_CHAT, "message_thread_id": thread_id, "text": text,
               "disable_web_page_preview": True}
    try:
        telegram_call(token, "sendMessage", payload)
        return None
    except urllib.error.HTTPError as error:
        return f"Telegram HTTP {error.code}: {error.read()[:200]!r}"
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        return f"Telegram: {error}"


# ---------------------------------------------------------------- git

def sync() -> str | None:
    pull = run("git", "pull", "--rebase", "--autostash")
    if pull.returncode != 0:
        return ("git pull --rebase --autostash selhal: "
                + md(pull.stderr or pull.stdout).splitlines()[0][:200])
    return None


def commit_and_push() -> str | None:
    render_ran = False
    check = run("python3", str(TOOLS / "deadlines.py"), "--check")
    if check.returncode != 0:
        run("python3", str(TOOLS / "deadlines.py"))
        render_ran = True

    # Jen vlastní soubory: Dnes.md, a renderované tabulky pouze když je renderer
    # právě přepsal. Nikdy `git add -A` — ve stromu může být cizí rozdělaná práce.
    paths = ["90 Meta/Dnes.md"]
    if render_ran:
        paths += [str(p.relative_to(VAULT)) for p in RENDERED]
    run("git", "add", *paths)
    diff = run("git", "diff", "--cached", "--quiet")
    if diff.returncode == 0:
        return None
    stamp = date.today().isoformat()
    commit = run("git", "commit", "-m", f"Dnes: {stamp}")
    if commit.returncode != 0:
        return "git commit selhal: " + md(commit.stderr)[:200]
    push = run("git", "push")
    if push.returncode != 0:
        return "git push selhal: " + md(push.stderr)[:200]
    return None


# ---------------------------------------------------------------- main

def main() -> int:
    dry = "--dry" in sys.argv[1:]
    today = date.today()

    error = None if dry else sync()
    note, message = build_note(today, error)

    send_error = None
    if not dry:
        send_error = send_telegram(message)
        if send_error:
            print(f"telegram: {send_error}", file=sys.stderr)

    if send_error:
        note = note.replace(
            "<!-- Přepisuje denní rutina",
            f'<!-- Telegram: {send_error} -->\n\n<!-- Přepisuje denní rutina',
        )

    if dry:
        print(note)
        print("--- telegram ---")
        print(message)
        return 0

    NOTE.write_text(note, encoding="utf-8")
    if error:
        print(f"rutina: {error}", file=sys.stderr)
        return 1

    git_error = commit_and_push()
    if git_error:
        print(f"rutina: {git_error}", file=sys.stderr)
        return 1
    print(f"dnes: ok ({NOTE.name}, commit, push{' , telegram' if not send_error else ''})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
