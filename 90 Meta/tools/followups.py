#!/usr/bin/env python3
"""Přihlášky a follow-upy: jedno YAML jako zdroj, tabulka a denní řádky jako výstup.

Použití:
    python3 "90 Meta/tools/followups.py"              # tabulka do terminálu
    python3 "90 Meta/tools/followups.py" --lines      # řádky pro brief.py
    python3 "90 Meta/tools/followups.py" --json       # strojový výstup
    python3 "90 Meta/tools/followups.py" --render     # přepíše blok v Applications.md
    python3 "90 Meta/tools/followups.py" --check      # nic nezapíše; 1 = chyba nebo starý blok
    python3 "90 Meta/tools/followups.py" --today 2026-12-01 --lines
    python3 "90 Meta/tools/followups.py" --data /tmp/pipeline.yaml --lines

Zdroj: `80 Career/Pipeline.yaml`
Výstup: blok `<!-- generated:pipeline -->` v `80 Career/Applications.md`
a volitelně řádky, které `brief.py` vloží do `Dnes.md`.
"""

from __future__ import annotations

import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover
    sys.exit("Chybí PyYAML. Doinstaluj: python3 -m pip install pyyaml")

VAULT = Path(__file__).resolve().parents[2]
PIPELINE = VAULT / "80 Career" / "Pipeline.yaml"
APPLICATIONS = VAULT / "80 Career" / "Applications.md"

BLOCK = re.compile(
    r"<!--\s*generated:pipeline\s*-->(?P<body>.*?)<!--\s*/generated:pipeline\s*-->",
    re.DOTALL,
)

STATUSES = {
    "target": "cíl",
    "applied": "odesláno",
    "replied": "odpověď",
    "interview": "pohovor",
    "task": "úkol",
    "offer": "nabídka",
    "accepted": "přijato",
    "rejected": "ne",
    "ghosted": "ticho",
    "paused": "pauza",
}
CLOSED = {"accepted", "rejected", "ghosted", "paused"}
OPEN = set(STATUSES) - CLOSED


def die(msg: str) -> None:
    sys.exit(f"followups: {msg}")


def as_date(value, where: str) -> date | None:
    if value is None or value == "":
        return None
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        die(f"{where}: {value!r} není ISO datum (YYYY-MM-DD)")


def short_date(day: date | None) -> str:
    return f"{day.day}. {day.month}." if day else "—"


def plural_cs(count: int, one: str, few: str, many: str) -> str:
    if count == 1:
        return one
    if 2 <= count <= 4:
        return few
    return many


def delta_label(day: date, today: date) -> str:
    diff = (day - today).days
    if diff < 0:
        return f"propadlo o {abs(diff)} {plural_cs(abs(diff), 'den', 'dny', 'dní')}"
    if diff == 0:
        return "dnes"
    if diff == 1:
        return "zítra"
    if diff < 7:
        return f"za {diff} {plural_cs(diff, 'den', 'dny', 'dní')}"
    return f"za {diff} dní"


def load(path: Path = PIPELINE) -> dict:
    if not path.exists():
        return {"updated": None, "entries": []}
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as error:
        die(f"{path.name}: {error}")
    if not isinstance(data, dict):
        die(f"{path.name}: očekávám mapu s klíči updated a entries")
    entries = data.get("entries") or []
    if not isinstance(entries, list):
        die(f"{path.name}: entries musí být seznam")

    seen: set[str] = set()
    for index, entry in enumerate(entries, 1):
        if not isinstance(entry, dict):
            die(f"{path.name}: záznam #{index} není mapa")
        for key in ("id", "company", "role", "status"):
            if not str(entry.get(key) or "").strip():
                die(f"{path.name}: záznam #{index} nemá {key}")
        ident = str(entry["id"]).strip()
        if ident in seen:
            die(f"{path.name}: duplicitní id {ident!r}")
        seen.add(ident)
        status = str(entry["status"]).strip()
        if status not in STATUSES:
            die(f"{path.name}: {ident} má neznámý status {status!r}")
        applied = as_date(entry.get("applied"), f"{path.name}:{ident}:applied")
        due = as_date(entry.get("due"), f"{path.name}:{ident}:due")
        if applied and due and due < applied:
            die(f"{path.name}: {ident}: due {due} je před applied {applied}")
        if status in OPEN and due is None:
            die(f"{path.name}: {ident}: otevřený záznam musí mít due")
        if status in OPEN and not str(entry.get("next_action") or "").strip():
            die(f"{path.name}: {ident}: otevřený záznam musí mít next_action")
    return data


def active(data: dict) -> list[dict]:
    return [entry for entry in data.get("entries") or [] if entry["status"] in OPEN]


def by_due(entries: list[dict]) -> list[dict]:
    return sorted(entries, key=lambda entry: (as_date(entry.get("due"), "due") or date.max,
                                              str(entry["company"]).lower(), str(entry["id"])))


def line(entry: dict, today: date) -> str:
    due = as_date(entry.get("due"), "due")
    assert due is not None
    action = str(entry.get("next_action") or STATUSES[entry["status"]]).strip()
    return (
        f"- **{entry['company']}** — {entry['role']}: {action} "
        f"({short_date(due)}, {delta_label(due, today)})"
    )


def brief_lines(today: date, horizon: int = 7, limit: int = 3,
                data_path: Path = PIPELINE) -> list[str]:
    """Řádky pro `Dnes.md`: propadlé a nejbližší follow-upy.

    Daleké položky se do denního přehledu necpou; objeví se, až se přiblíží.
    """
    data = load(data_path)
    rows = [
        entry for entry in by_due(active(data))
        if (as_date(entry.get("due"), "due") or date.max) <= today + timedelta(days=horizon)
    ]
    lines = [line(entry, today) for entry in rows[:limit]]
    if len(rows) > limit:
        lines.append(f"- … a další {len(rows) - limit} {plural_cs(len(rows) - limit, 'položka', 'položky', 'položek')}")
    return lines


def esc(text: object) -> str:
    return str(text or "").replace("|", "\\|").replace("\n", " ").strip()


def table(data: dict, today: date) -> str:
    entries = sorted(
        data.get("entries") or [],
        key=lambda entry: (entry["status"] in CLOSED,
                           as_date(entry.get("due"), "due") or date.max,
                           str(entry["company"]).lower()),
    )
    lines = [
        "| Firma | Role | Stav | Odesláno | Další krok | Termín | Zdroj |",
        "|---|---|---|---|---|---|---|",
    ]
    if not entries:
        lines.append("| — | — | — | — | — | — | — |")
    for entry in entries:
        due = as_date(entry.get("due"), "due")
        applied = as_date(entry.get("applied"), "due")
        lines.append(
            "| "
            + " | ".join([
                esc(entry["company"]),
                esc(entry["role"]),
                esc(STATUSES[entry["status"]]),
                esc(short_date(applied)),
                esc(entry.get("next_action") or ""),
                esc(short_date(due)),
                esc(entry.get("source") or ""),
            ])
            + " |"
        )
    return "\n".join(lines)


def render_block(data: dict, today: date) -> str:
    updated = as_date(data.get("updated"), "updated")
    stamp = f" (aktualizováno {short_date(updated)} {updated.year})" if updated else ""
    origin = (
        f"*Z `80 Career/Pipeline.yaml`{stamp} · "
        "needituj uvnitř bloku, přepíše se*"
    )
    return f"<!-- generated:pipeline -->\n{table(data, today)}\n\n{origin}\n<!-- /generated:pipeline -->"


def check_block(data: dict, today: date) -> int:
    if not APPLICATIONS.exists():
        die(f"chybí {APPLICATIONS.relative_to(VAULT)}")
    text = APPLICATIONS.read_text(encoding="utf-8")
    match = BLOCK.search(text)
    if not match:
        print("chybí blok <!-- generated:pipeline --> v Applications.md")
        return 1
    want = render_block(data, today)
    if match.group(0) != want:
        print("would update: 80 Career/Applications.md")
        return 1
    print("nic ke změně")
    return 0


def main() -> int:
    argv = sys.argv[1:]
    flags: set[str] = set()
    data_path = PIPELINE
    today = date.today()
    index = 0
    while index < len(argv):
        arg = argv[index]
        if arg in ("--data", "--today"):
            if index + 1 >= len(argv):
                die(f"{arg} potřebuje hodnotu")
            value = argv[index + 1]
            if arg == "--data":
                data_path = Path(value)
            else:
                try:
                    today = date.fromisoformat(value)
                except ValueError:
                    die(f"--today: {value!r} není ISO datum")
            index += 2
            continue
        if arg in ("--lines", "--json", "--render", "--check"):
            flags.add(arg)
            index += 1
            continue
        if arg.startswith("--"):
            die(f"neznámý přepínač: {arg}")
        die(f"neočekávaný argument: {arg}")

    data = load(data_path)
    if "--check" in flags:
        return check_block(data, today)
    if "--render" in flags:
        want = render_block(data, today)
        text = APPLICATIONS.read_text(encoding="utf-8")
        if not BLOCK.search(text):
            die("v Applications.md chybí blok <!-- generated:pipeline -->")
        updated = BLOCK.sub(want, text)
        if updated != text:
            APPLICATIONS.write_text(updated, encoding="utf-8")
            print("updated: 80 Career/Applications.md")
        else:
            print("nic ke změně")
        return 0
    if "--json" in flags:
        print(json.dumps({"today": today.isoformat(), "entries": data.get("entries") or []},
                         ensure_ascii=False, indent=2))
        return 0
    if "--lines" in flags:
        print("\n".join(brief_lines(today, data_path=data_path)))
        return 0
    print(table(data, today))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
