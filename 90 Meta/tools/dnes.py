#!/usr/bin/env python3
"""Ranní přehled: `brief.py` ho vykreslí, tenhle skript ho doručí.

Běží z timeru, ne z chatu — nespoléhá na to, že je otevřené GUI harnessu.

    1. git pull --rebase --autostash
    2. deadlines.py --check (a případná regenerace)
    3. followups.py --check/--render (tabulka přihlášek z Pipeline.yaml)
    4. brief.py --publish  →  90 Meta/calendar/<datum>/ + 90 Meta/Dnes.md
    5. Telegram do topicu „Denní přehled" z vygenerovaného brief.md
    6. commit jen Dnes.md, calendar/<datum>/ a regenerované tabulky; push

    python3 "90 Meta/tools/dnes.py"          # naostro
    python3 "90 Meta/tools/dnes.py" --dry    # jen vypíše, co by poslal
    python3 "90 Meta/tools/dnes.py" --force  # pošle i když dnes už odesláno
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover
    sys.exit("Chybí PyYAML: python3 -m pip install pyyaml")

TOOLS = Path(__file__).resolve().parent
VAULT = TOOLS.parents[1]
SOURCE = VAULT / "90 Meta" / "Termíny.yaml"
NOTE = VAULT / "90 Meta" / "Dnes.md"
CALENDAR = VAULT / "90 Meta" / "calendar"
RENDERED = [VAULT / "10 Semesters" / "S3 - ZS 2026-27.md", VAULT / "Home.md"]

CREDENTIALS = Path.home() / ".dsh" / ".credentials.yaml"
TOPIC_CACHE = VAULT.parent / ".tools" / "cache" / "dnes-topic.json"
SENT_CACHE = VAULT.parent / ".tools" / "cache" / "dnes-sent.json"
TELEGRAM_CHAT = -1004396870904
TOPIC_NAME = "Denní přehled"
TELEGRAM_MAX_LINES = 40


# ---------------------------------------------------------------- helpers

def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(args, cwd=VAULT, text=True, capture_output=True, timeout=180)


def md(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def plain(text: str) -> str:
    """Telegram posíláme bez parse_mode, takže markdown musí pryč."""
    text = re.sub(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"^#{1,6}\s*", "", text)
    return text.rstrip()


def brief_body(day: date) -> str:
    path = CALENDAR / day.isoformat() / "brief.md"
    if not path.exists():
        return ""
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        text = text.split("---", 2)[-1]
    return text.strip()


def telegram_blocks(day: date) -> list[tuple[str | None, list[str]]]:
    """brief.md → [(nadpis, řádky)]; H1 s názvem dne má nadpis None."""
    blocks: list[tuple[str | None, list[str]]] = []
    for line in brief_body(day).splitlines():
        text = line.strip()
        if not text:
            continue
        if text.startswith("<!--"):
            continue
        if text.startswith("## "):
            blocks.append((plain(text[3:]), []))
            continue
        if not blocks:
            blocks.append((None, []))
        blocks[-1][1].append(plain(text[2:] if text.startswith("- ") else text))
    return blocks


def telegram_text(day: date) -> str:
    """Krátká verze krájí po sekcích, ne uprostřed: sekce je celá, nebo není."""
    out: list[str] = []
    truncated = False
    for heading, items in telegram_blocks(day):
        if heading is None:  # H1 s názvem dne, ne odrážka
            chunk = [item for item in items]
        else:
            chunk = [heading] + [f"• {item}" for item in items]
        if not chunk:
            continue
        if not out and len(chunk) > TELEGRAM_MAX_LINES:
            out = chunk[: TELEGRAM_MAX_LINES - 1] + ["…"]
            truncated = False
            break
        if len(out) + 1 + len(chunk) > TELEGRAM_MAX_LINES:
            truncated = True
            break
        if out:
            out.append("")
        out += chunk
    if truncated:
        out += ["", "…"]
    return "\n".join(out)


# ---------------------------------------------------------------- telegram

def bot_token() -> str | None:
    try:
        data = yaml.safe_load(CREDENTIALS.read_text(encoding="utf-8")) or {}
    except OSError:
        return None
    token = (data.get("refs") or {}).get("TELEGRAM_BOT_TOKEN")
    return str(token) if token else None


def telegram_call(token: str, method: str, payload: dict) -> dict:
    request = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/{method}",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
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
    if not text:
        return "Telegram: brief.md je prázdný"
    token = bot_token()
    if not token:
        return "Telegram: token nenalezen v ~/.dsh/.credentials.yaml"
    thread_id = topic_thread_id(token)
    if thread_id is None:
        return f'Telegram: topic "{TOPIC_NAME}" chybí'
    try:
        telegram_call(token, "sendMessage", {
            "chat_id": TELEGRAM_CHAT,
            "message_thread_id": thread_id,
            "text": text,
            "disable_web_page_preview": True,
        })
        return None
    except urllib.error.HTTPError as error:
        return f"Telegram HTTP {error.code}: {error.read().decode(errors='replace')[:160]}"
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        return f"Telegram: {error}"


# ---------------------------------------------------------------- pipeline

def sent_today(day: date) -> bool:
    """Jeden přehled denně. Bez toho každé ruční spuštění pošle další kopii."""
    try:
        seen = json.loads(SENT_CACHE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return seen.get("date") == day.isoformat()


def mark_sent(day: date) -> None:
    from datetime import datetime
    SENT_CACHE.parent.mkdir(parents=True, exist_ok=True)
    SENT_CACHE.write_text(
        json.dumps({"date": day.isoformat(), "sentAt": datetime.now().isoformat(timespec="seconds")}),
        encoding="utf-8",
    )


def sync() -> str | None:
    pull = run("git", "pull", "--rebase", "--autostash")
    if pull.returncode != 0:
        first = (pull.stderr or pull.stdout).strip().splitlines()
        return "git pull --rebase --autostash selhal: " + md(first[0] if first else "?")[:200]
    return None


def render_deadlines() -> bool:
    check = run("python3", str(TOOLS / "deadlines.py"), "--check")
    if check.returncode != 0:
        run("python3", str(TOOLS / "deadlines.py"))
        return True
    return False


def render_pipeline() -> bool:
    """Applications.md je generovaná z Pipeline.yaml; držet blok v sync."""
    check = run("python3", str(TOOLS / "followups.py"), "--check")
    if check.returncode != 0:
        run("python3", str(TOOLS / "followups.py"), "--render")
        return True
    return False


def google_health() -> str | None:
    """Upozorni, když Google Calendar token vypršel; jinak mlč."""
    script = VAULT.parent / ".tools" / "gcal-health.mjs"
    if not script.exists() or shutil.which("node") is None:
        return None
    check = run("node", str(script))
    if check.returncode == 0:
        return None
    return "Google Calendar: token vypršel/odvolán — spusť `node .tools/gcal-auth.mjs`."


def build_brief() -> str | None:
    made = run("python3", str(TOOLS / "brief.py"), "--publish")
    if made.returncode != 0:
        detail = (made.stderr or made.stdout).strip().splitlines()
        return "brief.py selhal: " + md(detail[-1] if detail else f"exit {made.returncode}")[:200]
    return None


def clear_markers() -> None:
    """brief.py drží komentáře z minula; po úspěšném odeslání ten starý nesmí zůstat."""
    if not NOTE.exists():
        return
    body = NOTE.read_text(encoding="utf-8")
    kept = [line for line in body.splitlines() if not line.strip().startswith("<!-- Telegram:")]
    cleaned = "\n".join(kept).rstrip("\n") + "\n"
    if cleaned != body:
        NOTE.write_text(cleaned, encoding="utf-8")


def append_marker(text: str) -> None:
    if not NOTE.exists():
        return
    body = NOTE.read_text(encoding="utf-8").rstrip("\n")
    NOTE.write_text(body + f"\n\n<!-- {text} -->\n", encoding="utf-8")


def commit_and_push(day: date, rendered: bool, pipeline: bool = False) -> str | None:
    paths = ["90 Meta/Dnes.md", f"90 Meta/calendar/{day.isoformat()}"]
    if rendered:
        paths += [str(p.relative_to(VAULT)) for p in RENDERED]
    if pipeline:
        paths.append("80 Career/Applications.md")
    run("git", "add", *paths)
    if run("git", "diff", "--cached", "--quiet").returncode == 0:
        return None
    commit = run("git", "commit", "-m", f"Dnes: {day.isoformat()}")
    if commit.returncode != 0:
        return "git commit selhal: " + md(commit.stderr)[:200]
    push = run("git", "push")
    if push.returncode != 0:
        return "git push selhal: " + md(push.stderr)[:200]
    return None


def main() -> int:
    dry = "--dry" in sys.argv[1:]
    force = "--force" in sys.argv[1:]
    day = date.today()

    error = None if dry else sync()
    rendered = False if dry else render_deadlines()
    pipeline = False if dry else render_pipeline()
    brief_error = None if dry else build_brief()
    health = None if dry else google_health()
    if health and not dry:
        append_marker(f"Telegram: {health}")

    remote = telegram_text(day)
    if health:
        remote = f"⚠️ {health}\n\n{remote}"
    send_error = None
    skipped = False
    if not dry:
        if sent_today(day) and not force:
            skipped = True
        else:
            send_error = send_telegram(remote)
            if not send_error:
                mark_sent(day)

    if send_error and not brief_error:
        append_marker(send_error)
    elif not send_error and not dry:
        clear_markers()

    if dry:
        print(remote or "(brief.md prázdný)")
        return 0

    if brief_error:
        print(brief_error, file=sys.stderr)
        return 1
    if error:
        print(error, file=sys.stderr)
        return 1
    git_error = commit_and_push(day, rendered, pipeline)
    if git_error:
        print(git_error, file=sys.stderr)
        return 1
    telegram = "už odesláno dřív" if skipped else ("chyba" if send_error else "odesláno")
    print(f"dnes: ok ({day.isoformat()}, commit, push, telegram: {telegram})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
