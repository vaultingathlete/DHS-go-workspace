#!/usr/bin/env python3
"""Vygeneruj `90 Meta/focus-calendar.ics` — fokus bloky, shutdown a týdenní reset.

Použití:
    python3 "90 Meta/tools/focus_calendar.py"

Import do telefonu jako samostatný kalendář „DSH – fokus". Není to oficiální
školní kalendář; školní termíny zůstávají v `school-calendar.ics`.
"""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

VAULT = Path(__file__).resolve().parents[2]
OUT = VAULT / "90 Meta" / "focus-calendar.ics"
TZ = "Europe/Prague"
STAMP = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def esc(text: str) -> str:
    return (str(text).replace("\\", "\\\\").replace(";", "\\;")
            .replace(",", "\\,").replace("\n", "\\n"))


def fold(line: str) -> str:
    out, cur, size = [], "", 0
    for char in line:
        size_char = len(char.encode())
        if size + size_char > 73:
            out.append(cur)
            cur, size = " ", 1
        cur += char
        size += size_char
    out.append(cur)
    return "\r\n".join(out)


def alarm(trigger: str, text: str) -> list[str]:
    return [
        "BEGIN:VALARM",
        f"TRIGGER:{trigger}",
        "ACTION:DISPLAY",
        fold(f"DESCRIPTION:{esc(text)}"),
        "END:VALARM",
    ]


def event(uid: str, summary: str, start: str, end: str, rrule: str,
          description: str, alarms: list[tuple[str, str]]) -> list[str]:
    lines = [
        "BEGIN:VEVENT",
        f"UID:{uid}@school-vault",
        f"DTSTAMP:{STAMP}",
        "SEQUENCE:1",
        f"DTSTART;TZID={TZ}:{start}",
        f"DTEND;TZID={TZ}:{end}",
        f"RRULE:{rrule}",
        fold(f"SUMMARY:{esc(summary)}"),
        fold(f"DESCRIPTION:{esc(description)}"),
        "TRANSP:OPAQUE",
    ]
    for trigger, text in alarms:
        lines += alarm(trigger, text)
    lines.append("END:VEVENT")
    return lines


lines = [
    "BEGIN:VCALENDAR",
    "VERSION:2.0",
    "PRODID:-//school-vault//focus//CS",
    "CALSCALE:GREGORIAN",
    "METHOD:PUBLISH",
    f"X-WR-TIMEZONE:{TZ}",
    "X-WR-CALNAME:DSH – fokus",
]

lines += event(
    "focus-block",
    "DSH fokus — 25 minut",
    "20261201T170000",
    "20261201T172500",
    "FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR;UNTIL=20261220T155959Z",
    "Jeden blok. Telefon v šuplíku, jeden úkol, timer. Když nejde, stačí 10 minut.",
    [("-PT10M", "fokus za 10 minut"), ("PT0S", "začni teď")],
)

lines += event(
    "shutdown",
    "DSH shutdown — 5 minut",
    "20261201T213000",
    "20261201T213500",
    "FREQ=DAILY;UNTIL=20270103T203459Z",
    "Zítřejší jedna věc. Telefon pryč. Spát.",
    [("-PT5M", "shutdown za 5 minut"), ("PT0S", "zavři den")],
)

lines += event(
    "weekly-review",
    "DSH týdenní reset — 20 minut",
    "20261206T180000",
    "20261206T182000",
    "FREQ=WEEKLY;BYDAY=SU;UNTIL=20270103T175959Z",
    "Co vyšlo, co ne, co příští týden. Tři priority, ne deset.",
    [("-PT15M", "reset za 15 minut"), ("PT0S", "začni reset")],
)

lines.append("END:VCALENDAR")
OUT.write_text("\r\n".join(lines) + "\r\n", encoding="utf-8")
print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
