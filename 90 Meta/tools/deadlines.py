#!/usr/bin/env python3
"""Vygeneruje tabulky termínů z `90 Meta/Termíny.yaml` do označených bloků.

Použití:
    python3 "90 Meta/tools/deadlines.py"          # přepíše bloky, které se změnily
    python3 "90 Meta/tools/deadlines.py" --check  # nic nezapíše, skončí 1 když je co doplnit

Blok v notě vypadá takhle (atributy jsou volitelné):

    <!-- generated:deadlines semester=S3 columns=date,what,course,status -->
    <!-- /generated:deadlines -->

Atributy:
    semester   S3 | "MU S1" | all (výchozí all)
    columns    podmnožina date,what,course,status (výchozí všechny čtyři)
    from       all (výchozí) | today — today vyhodí řádky, jejichž konec je před dneškem
    limit      max. počet řádků, 0 = bez limitu
"""

from __future__ import annotations

import re
import shlex
import sys
from datetime import date
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover
    sys.exit("Chybí PyYAML. Doinstaluj: python3 -m pip install pyyaml")

VAULT = Path(__file__).resolve().parents[2]
SOURCE = VAULT / "90 Meta" / "Termíny.yaml"
GENERATED = f"`{SOURCE.relative_to(VAULT).as_posix()}`"

BLOCK = re.compile(
    r"<!--\s*generated:deadlines(?P<attrs>[^>]*?)-->(?P<body>.*?)<!--\s*/generated:deadlines\s*-->",
    re.DOTALL,
)

HEADERS = {"date": "Datum", "what": "Co", "course": "Předmět", "status": "Stav"}


def die(msg: str) -> None:
    sys.exit(f"deadlines: {msg}")


def parse_attrs(raw: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for token in shlex.split(raw or ""):
        if "=" not in token:
            die(f"atribut markeru bez hodnoty: {token!r}")
        key, value = token.split("=", 1)
        out[key.strip()] = value.strip()
    return out


def as_date(value, where: str) -> date:
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        die(f"{where}: {value!r} není ISO datum")


def date_label(event: dict, where: str) -> str:
    start = as_date(event["date"], where)
    if event.get("label"):
        label = str(event["label"])
    elif event.get("date_end"):
        end = as_date(event["date_end"], where)
        if (end.year, end.month) == (start.year, start.month):
            label = f"{start.day}.–{end.day}. {start.month}."
        else:
            label = f"{start.day}. {start.month}.–{end.day}. {end.month}."
    else:
        label = f"{start.day}. {start.month}."
    if event.get("week_label"):
        label += f" ({event['week_label']})"
    return label


def cell(event: dict, column: str, where: str) -> str:
    if column == "date":
        return date_label(event, where)
    if column == "what":
        return str(event["what"])
    if column == "course":
        code = event.get("course")
        return f"[[{code}]]" if code else ""
    if column == "status":
        return str(event.get("status", ""))
    die(f"neznámý sloupec {column!r}")


def render(attrs: dict[str, str], events: list[dict], today: date, source_date: str = "") -> str:
    semester = attrs.get("semester", "all").replace("MU-S1", "MU S1")
    columns = [c.strip() for c in attrs.get("columns", ",".join(HEADERS)).split(",") if c.strip()]
    for column in columns:
        if column not in HEADERS:
            die(f"neznámý sloupec v markeru: {column!r}")

    rows = [e for e in events if semester == "all" or str(e.get("semester", "")) == semester]
    if attrs.get("from", "all") == "today":
        # Podle začátku, ne konce: rozsah, který už začal, do "nejbližších" nepatří.
        rows = [e for e in rows if as_date(e["date"], "") >= today]
    rows.sort(key=lambda e: (as_date(e["date"], ""), as_date(e.get("date_end") or e["date"], "")))

    limit = int(attrs.get("limit", "0") or 0)
    if limit > 0:
        rows = rows[:limit]

    lines = [
        "| " + " | ".join(HEADERS[c] for c in columns) + " |",
        "|" + "---|" * len(columns),
    ]
    for event in rows:
        lines.append("| " + " | ".join(cell(event, c, "") for c in columns) + " |")
    lines.append("")
    origin = f"*Z {GENERATED}" + (f" (aktualizováno {source_date})" if source_date else "") + " · needituj uvnitř bloku, přepíše se*"
    lines.append(origin)
    return "\n".join(lines)


def main() -> int:
    data = yaml.safe_load(SOURCE.read_text(encoding="utf-8")) or {}
    events = data.get("events") or []
    if not events:
        die(f"{SOURCE.name} neobsahuje žádné events")
    for index, event in enumerate(events, 1):
        if "date" not in event:
            die(f"event #{index} nemá date")
        if "what" not in event:
            die(f"event #{index} nemá what")

    today = date.today()
    stamp = data.get("updated")
    source_date = f"{stamp.day}. {stamp.month}. {stamp.year}" if isinstance(stamp, date) else ""
    check = "--check" in sys.argv[1:]
    changed: list[Path] = []

    for path in sorted(VAULT.rglob("*.md")):
        if ".git" in path.parts or "99 Trash" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        if "generated:deadlines" not in text:
            continue

        def replace(match: re.Match) -> str:
            attrs = parse_attrs(match.group("attrs"))
            body = render(attrs, events, today, source_date)
            return (
                f"<!-- generated:deadlines{match.group('attrs')}-->\n"
                f"{body}\n"
                "<!-- /generated:deadlines -->"
            )

        updated = BLOCK.sub(replace, text)
        if updated != text:
            changed.append(path.relative_to(VAULT))
            if not check:
                path.write_text(updated, encoding="utf-8")

    for name in changed:
        print(("would update: " if check else "updated: ") + str(name))
    if not changed:
        print("nic ke změně")
    return 1 if (check and changed) else 0


if __name__ == "__main__":
    raise SystemExit(main())
