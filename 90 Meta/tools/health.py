#!/usr/bin/env python3
"""Health check for the tools and accesses the morning brief depends on.

Použití:
    python3 "90 Meta/tools/health.py"          # jen problémy / shrnutí
    python3 "90 Meta/tools/health.py" --full   # všechny kontroly
    python3 "90 Meta/tools/health.py" --json   # strojový výstup

Nikdy nevypisuje tokeny ani obsah credential souborů. Každá kontrola má
timeout, takže jeden mrtvý přístup nezablokuje celý brief.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover
    sys.exit("Chybí PyYAML. Doinstaluj: python3 -m pip install pyyaml")

VAULT = Path(__file__).resolve().parents[2]
WORKSPACE = VAULT.parent
SECRETS = WORKSPACE / ".secrets"
DSH_HOME = Path(os.environ.get("DSH_HOME", Path.home() / ".dsh"))
DSH_CREDS = DSH_HOME / ".credentials.yaml"
TELEGRAM_STATUS = DSH_HOME / "telegram" / "status.json"
GITHUB_CONFIG = WORKSPACE / ".config-gh" / "hosts.yml"

ICON = {"ok": "✅", "warn": "⚠️", "fail": "❌"}


def result(name: str, status: str, detail: str = "", fix: str = "") -> dict:
    return {"name": name, "status": status, "detail": detail, "fix": fix}


def version_check(name: str, command: list[str], timeout: int = 10) -> dict:
    try:
        proc = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
    except FileNotFoundError:
        return result(name, "fail", "není nainstalovaný", "doinstaluj nebo oprav PATH")
    except subprocess.TimeoutExpired:
        return result(name, "fail", "timeout", "zkontroluj instalaci")
    except OSError as error:
        return result(name, "fail", str(error)[:120], "zkontroluj instalaci")
    output = (proc.stdout or proc.stderr).strip().splitlines()
    line = output[0].strip() if output else ""
    if proc.returncode == 0 and line:
        return result(name, "ok", line[:100])
    return result(name, "fail", line[:120] or f"exit {proc.returncode}", "zkontroluj instalaci")


def python_check() -> dict:
    if sys.version_info < (3, 10):
        return result("Python", "fail", f"{sys.version_info.major}.{sys.version_info.minor}", "potřebuješ 3.10+")
    return result("Python", "ok", f"{sys.version_info.major}.{sys.version_info.minor}")


def file_age(path: Path) -> int | None:
    try:
        return int((time.time() - path.stat().st_mtime) // 86400)
    except OSError:
        return None


def google_check() -> dict:
    client_path = SECRETS / "google-client.json"
    token_path = SECRETS / "google-token.json"
    try:
        client = json.loads(client_path.read_text(encoding="utf-8"))
        token = json.loads(token_path.read_text(encoding="utf-8"))
        refresh = token.get("refresh_token")
    except (OSError, ValueError):
        return result("Google", "fail", "chybí client nebo token", "spusť node .tools/gcal-auth.mjs")
    if not refresh:
        return result("Google", "fail", "chybí refresh token", "spusť node .tools/gcal-auth.mjs")
    body = urllib.parse.urlencode({
        "client_id": client.get("client_id"),
        "client_secret": client.get("client_secret"),
        "refresh_token": refresh,
        "grant_type": "refresh_token",
    }).encode()
    request = urllib.request.Request(
        "https://oauth2.googleapis.com/token",
        data=body,
        headers={"content-type": "application/x-www-form-urlencoded"},
    )
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            payload = json.loads(response.read())
    except urllib.error.HTTPError as error:
        detail = "token vypršel nebo byl odvolán" if error.code in (400, 401) else f"HTTP {error.code}"
        return result("Google", "fail", detail, "spusť node .tools/gcal-auth.mjs")
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        return result("Google", "fail", str(error)[:120], "zkontroluj síť")
    if not payload.get("access_token"):
        return result("Google", "fail", "refresh nevrátil access token", "spusť node .tools/gcal-auth.mjs")
    scope = str(token.get("scope") or "")
    if "gmail.modify" not in scope:
        return result("Google", "warn", "kalendář OK, Gmail scope chybí", "spusť node .tools/gcal-auth.mjs")
    return result("Google", "ok", "Calendar + Gmail")


def telegram_check() -> dict:
    try:
        data = yaml.safe_load(DSH_CREDS.read_text(encoding="utf-8")) or {}
        token = (data.get("refs") or {}).get("TELEGRAM_BOT_TOKEN")
    except (OSError, yaml.YAMLError):
        return result("Telegram", "fail", "chybí credential store", "nastav TELEGRAM_BOT_TOKEN")
    if not token:
        return result("Telegram", "fail", "token není uložený", "nastav TELEGRAM_BOT_TOKEN")
    try:
        with urllib.request.urlopen(f"https://api.telegram.org/bot{token}/getMe", timeout=15) as response:
            payload = json.loads(response.read())
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError) as error:
        return result("Telegram", "fail", str(error)[:120], "zkontroluj token a síť")
    if not payload.get("ok"):
        return result("Telegram", "fail", "getMe selhal", "zkontroluj token")
    username = (payload.get("result") or {}).get("username") or "bot"
    state = ""
    try:
        state = json.loads(TELEGRAM_STATUS.read_text(encoding="utf-8")).get("state", "")
    except (OSError, ValueError):
        pass
    if state and state != "running":
        return result("Telegram", "warn", f"@{username}, stav {state}", "zkontroluj runtime bota")
    return result("Telegram", "ok", f"@{username}")


def github_check() -> dict:
    gh = WORKSPACE / ".tools" / "gh_2.104.0_linux_amd64" / "bin" / "gh"
    if gh.exists():
        env = dict(os.environ, GH_CONFIG_DIR=str(WORKSPACE / ".config-gh"))
        try:
            proc = subprocess.run([str(gh), "auth", "status"], capture_output=True,
                                  text=True, timeout=20, env=env)
        except (OSError, subprocess.TimeoutExpired) as error:
            return result("GitHub", "warn", str(error)[:120], "zkontroluj gh")
        if proc.returncode == 0:
            match = re.search(r"Logged in to github\.com account (\S+)", proc.stdout + proc.stderr)
            return result("GitHub", "ok", f"@{match.group(1)}" if match else "přihlášeno")
        return result("GitHub", "warn", "gh není přihlášený", "spusť .tools/gh-device-login.sh")
    try:
        text = GITHUB_CONFIG.read_text(encoding="utf-8")
    except OSError:
        return result("GitHub", "warn", "hosts.yml není", "spusť .tools/gh-device-login.sh")
    match = re.search(r"oauth_token:\s*([^\s#]+)", text)
    if not match:
        return result("GitHub", "warn", "token není v hosts.yml", "spusť .tools/gh-device-login.sh")
    return result("GitHub", "ok", "token v hosts.yml")


def session_check(name: str, path: Path) -> dict:
    age = file_age(path)
    if age is None:
        return result(name, "warn", "session není", "vytvoř ji přes odpovídající login")
    if age > 14:
        return result(name, "warn", f"session {age} dní stará", "obnov session")
    return result(name, "ok", f"session {age} dní stará")


def optional_file(name: str, path: Path, warn_days: int = 7) -> dict:
    age = file_age(path)
    if age is None:
        return result(name, "ok", "není potřeba / není nastaveno")
    if age > warn_days:
        return result(name, "warn", f"soubor {age} dní starý", "obnov přístup")
    return result(name, "ok", f"session {age} dní stará")


def collect() -> list[dict]:
    checks = [
        python_check(),
        version_check("Node", ["node", "--version"]),
        version_check("Git", ["git", "--version"]),
        version_check("Pandoc", [str(WORKSPACE / ".tools" / "bin" / "pandoc"), "--version"]),
        version_check("LibreOffice", ["soffice", "--version"]),
        version_check("pdftotext", ["pdftotext", "-v"]),
        google_check(),
        telegram_check(),
        github_check(),
        session_check("IS MENDELU", SECRETS / "is-state.json"),
        session_check("IS MUNI", SECRETS / "is-muni-state.json"),
        optional_file("Gmail web (práce)", SECRETS / "gmail-web-work.json"),
        optional_file("OWA MENDELU", SECRETS / "owa-mendelu.json"),
    ]
    return checks


def brief_lines(results: list[dict] | None = None) -> list[str]:
    results = results or collect()
    issues = [item for item in results if item["status"] != "ok"]
    total = len(results)
    if not issues:
        return [f"- ✅ {total}/{total} nástrojů a přístupů v pořádku"]
    lines = []
    for item in issues:
        detail = f" — {item['detail']}" if item["detail"] else ""
        fix = f" · {item['fix']}" if item["fix"] else ""
        lines.append(f"- {ICON[item['status']]} **{item['name']}**{detail}{fix}")
    ok = total - len(issues)
    lines.append(f"- ✅ {ok}/{total} v pořádku")
    return lines


def full_lines(results: list[dict] | None = None) -> list[str]:
    results = results or collect()
    return [
        f"- {ICON[item['status']]} **{item['name']}** — {item['detail']}"
        + (f" · {item['fix']}" if item["fix"] else "")
        for item in results
    ]


def main() -> int:
    results = collect()
    if "--json" in sys.argv[1:]:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0
    lines = full_lines(results) if "--full" in sys.argv[1:] else brief_lines(results)
    print("\n".join(lines))
    return 1 if any(item["status"] == "fail" for item in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
