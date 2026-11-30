#!/usr/bin/env python3
"""Sestaví denní přehled z vaultu a uloží ho do `90 Meta/calendar/<datum>/`.

Použití:
    python3 "90 Meta/tools/brief.py"                  # dnešní den
    python3 "90 Meta/tools/brief.py" 2026-11-16       # konkrétní den
    python3 "90 Meta/tools/brief.py" --publish        # navíc přepíše 90 Meta/Dnes.md
    python3 "90 Meta/tools/brief.py" --check          # nic nezapíše, 1 = co chybí

Odkud se bere:
    - `90 Meta/Termíny.yaml` — termíny v oknech; propadlé jen ty se stavem,
      který není hotový (termín bez stavu je kalendářní fakt, ne závazek)
    - `Where we are - <Oblast>.md` — odrážky sekce „Čeká na" a text „Další krok"
    - `10 Semesters/*.md` — tabulky rozvrhu: `S3` (týdenní bloky) a `MU S1`
      (výuka v pátek, jednou za měsíc)
    - `90 Meta/Rozvrh.yaml` — kdy ten rozvrh platí: semestr, svátky, reading week,
      jednorázové přesuny a do kdy je ověřený
    - `80 Career/Pipeline.yaml` — otevřené přihlášky a follow-upy (viz followups.py)

Co se zapíše:
    90 Meta/calendar/<YYYY-MM-DD>/data.json   — vstupy, ze kterých přehled vznikl
    90 Meta/calendar/<YYYY-MM-DD>/brief.md    — přehled dne
    s `--publish` i 90 Meta/Dnes.md (stejný text; komentáře na konci Dnes.md zůstávají)

Okna (dnes = den přehledu):
    Hoří         propadlé termíny bez hotového stavu + „Čeká na", max 5
    Rozvrh        bloky výuky na ten den z obou škol
    Dnes a zítra dnešek až +2 dny
    Týden        dalších 7 dní po tomto okně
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

sys.path.insert(0, str(Path(__file__).resolve().parent))
from deadlines import as_date  # noqa: E402  (stejné hlášky a kontrola datumů)
import followups  # noqa: E402  (stejná složka; drží Pipeline.yaml)
import health as healthcheck  # noqa: E402  (stejná složka; health toolů a přístupů)

VAULT = Path(__file__).resolve().parents[2]
SOURCE = VAULT / "90 Meta" / "Termíny.yaml"
CALENDAR = VAULT / "90 Meta" / "calendar"
DNES = VAULT / "90 Meta" / "Dnes.md"

CZ_DAYS = ["po", "út", "st", "čt", "pá", "so", "ne"]
CZ_DAY_INDEX = {name: index for index, name in enumerate(CZ_DAYS)}

ROZVRH = VAULT / "90 Meta" / "Rozvrh.yaml"

SEMESTER_NOTES = {
    "S3": VAULT / "10 Semesters" / "S3 - ZS 2026-27.md",
    "MU S1": VAULT / "10 Semesters" / "MU S1 - ZS 2026-27.md",
}
HOT_LIMIT = 5
STALE_DAYS = 14

# (oblast, popisek v přehledu, nota) — popisky drží pořadí z Where we are.
AREAS = [
    ("courses", "Kurzy", VAULT / "20 Courses" / "Where we are - Courses.md"),
    ("writing", "Texty", VAULT / "30 Writing" / "Where we are - Writing.md"),
    ("research", "Výzkum", VAULT / "40 Research" / "Where we are - Research.md"),
    ("career", "Kariéra", VAULT / "80 Career" / "Where we are - Career.md"),
]

WAITING_HEADINGS = ("Čeká na", "Waiting on")
NEXT_HEADINGS = ("Další krok", "Next")
PLACEHOLDERS = ("nic", "nothing")


def die(msg: str) -> None:
    sys.exit(f"brief: {msg}")


def day_label(event: dict, today: date) -> str:
    """Datum (nebo rozsah) do řádku přehledu; rok jen když není letošní."""
    start = as_date(event["date"], "Termíny.yaml")
    if event.get("label"):
        label = str(event["label"])
    elif event.get("date_end"):
        end = as_date(event["date_end"], "Termíny.yaml")
        if (start.year, start.month) == (end.year, end.month):
            label = f"{start.day}.–{end.day}. {start.month}."
        else:
            label = f"{start.day}. {start.month}.–{end.day}. {end.month}."
    else:
        label = f"{start.day}. {start.month}."
    return label if start.year == today.year else f"{label} {start.year}"


def load_events() -> list[dict]:
    data = yaml.safe_load(SOURCE.read_text(encoding="utf-8")) or {}
    events = data.get("events") or []
    if not events:
        die(f"{SOURCE.name} neobsahuje žádné events")
    return events


def sections(path: Path) -> dict[str, str]:
    """`## Nadpis` → tělo sekce; frontmatter se zahodí."""
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):
        text = text.partition("---")[2].partition("---")[2]
    out: dict[str, str] = {}
    current = ""
    for line in text.splitlines():
        if line.startswith("## "):
            current = line[3:].strip()
            out[current] = ""
        elif current:
            out[current] += line + "\n"
    return out


def frontmatter(path: Path) -> dict[str, str]:
    """Jednoduché skalární klíče z frontmatteru stavové noty."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    head = text.partition("---")[2].partition("---")[0]
    out: dict[str, str] = {}
    for line in head.splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, value = line.split(":", 1)
            out[key.strip()] = value.strip()
    return out


def bullets(body: str) -> list[str]:
    return [line.strip() for line in body.splitlines() if line.strip().startswith("- ")]


def paragraph(body: str) -> str:
    return " ".join(line.strip() for line in body.splitlines() if line.strip())


def is_placeholder(line: str) -> bool:
    """„- Nic externího…" není čekání, je to zapsaná prázdnota."""
    text = line.removeprefix("- ").strip().lower()
    return text.startswith(PLACEHOLDERS)


def expand_codes(events: list[dict]) -> dict[str, str]:
    """„AZD" → „EBC-AZD", ale jen když zkratka ukazuje na jediný předmět."""
    short_to_full: dict[str, set[str]] = {}
    for event in events:
        code = str(event.get("course") or "").strip()
        if not code:
            continue
        short_to_full.setdefault(code, set()).add(code)
        if "-" in code:
            short_to_full.setdefault(code.split("-", 1)[1], set()).add(code)
    return {short: next(iter(full)) for short, full in short_to_full.items() if len(full) == 1}


def normalize_bullet(line: str, codes: dict[str, str]) -> str:
    """Odrážka stavové noty začíná kódem/oblastí; zkratku rozepíšeme na plný kód."""
    match = re.match(r"^- \*\*([^*]+)\*\*(.*)$", line)
    if not match:
        return line
    short, rest = match.group(1), match.group(2)
    return f"- **{codes.get(short, short)}**{rest}"


def deadline_line(event: dict, today: date) -> str:
    code = str(event.get("course") or "").strip()
    what = str(event["what"]).strip()
    prefix = f"- **{day_label(event, today)}** "
    return f"{prefix}{code} — {what}" if code else f"{prefix}{what}"


def overdue_line(event: dict) -> str:
    code = str(event.get("course") or "").strip()
    what = str(event["what"]).replace("**", "").strip()
    status = str(event.get("status") or "").strip()
    head = f"- **{code}** — " if code else "- "
    return f"{head}{what}" + (f" ({status})" if status else "")


def is_done(event: dict) -> bool:
    status = str(event.get("status") or "").lower()
    return any(word in status for word in ("proběhl", "hotovo", "splněno", "odevzdáno"))


def strip_links(text: str) -> str:
    return re.sub(r"\[\[([^\]|#]+)[^\]]*\]\]", r"\1", text).strip()


def table_rows(body: str) -> list[list[str]]:
    """Řádky markdown tabulky bez hlavičky a oddělovače."""
    out: list[list[str]] = []
    for line in body.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if not any(cells) or all(set(cell) <= set("-: ") for cell in cells):
            continue
        if cells[0].lower() in ("den", "kód"):
            continue
        out.append(cells)
    return out


def start_minutes(when: str) -> int:
    start = when.split("–")[0].replace(":", ".").lstrip("0") or "0"
    hours, _, minutes = start.partition(".")
    return int(hours) * 60 + int(minutes or 0)


def week_number(day: date, semester_start: date) -> int:
    """1 = první týden semestru."""
    return (day - semester_start).days // 7 + 1


def pef_blocks(day: date, weekday: int, semester_start: date) -> list[dict]:
    """Týdenní rozvrh PEF: Po–Pá, pravidelné bloky (vzor, ne kalendář).

    Typ může nést „(liché týdny)" / „(sudé týdny)" — takový blok se v opačném
    týdnu semestru vynechá (v UIS jsou to kurzy s OW „odd week").
    """
    path = SEMESTER_NOTES["S3"]
    if not path.exists():
        die(f"chybí {path.relative_to(VAULT)}")
    week = week_number(day, semester_start)
    blocks = []
    for cells in table_rows(sections(path).get("Rozvrh", "")):
        if len(cells) < 6:
            die(f"rozvrh S3: neočekávaný řádek {' | '.join(cells)}")
        when, room, course, kind, teacher = cells[1], cells[2], strip_links(cells[3]), cells[4], cells[5]
        if CZ_DAY_INDEX.get(cells[0].lower()) != weekday:
            continue
        parity = "liché" if "liché týdny" in kind else "sudé" if "sudé týdny" in kind else None
        if parity and (week % 2 == 0 if parity == "liché" else week % 2 == 1):
            continue
        if "nechodím" in kind:  # blok existuje, ale student ho nenavštěvuje
            continue
        kind = kind.split(" (")[0].strip()
        blocks.append({
            "school": "PEF", "time": when, "course": course, "room": room,
            "teacher": teacher, "start": start_minutes(when),
            "line": f"- **{when}** {course} — {kind}, {room} ({teacher})",
        })
    return blocks


def muni_blocks(day: date) -> list[dict]:
    """MU S1: výuka v pátek, jednou za měsíc; v tabulce jsou konkrétní data."""
    path = SEMESTER_NOTES["MU S1"]
    if not path.exists():
        die(f"chybí {path.relative_to(VAULT)}")
    year = int(re.search(r"ZS (\d{4})", path.name).group(1))
    blocks = []
    for cells in table_rows(sections(path).get("Předměty", "")):
        if len(cells) < 6 or not cells[0].startswith("[["):
            continue
        match = re.match(r"^(\S+)\s+(.+?)\s+(\d{1,2}:\d{2})$", cells[5])
        if not match:
            die(f"rozvrh MU S1: nerozpoznaný čas {cells[5]!r}")
        if CZ_DAY_INDEX.get(match.group(1).lower()) != day.weekday():
            continue
        days = [(int(d), int(m)) for d, m in re.findall(r"(\d{1,2})\.\s*(\d{1,2})\.", match.group(2))]
        if not any((year if month >= 8 else year + 1, month, d) == (day.year, day.month, day.day)
                   for d, month in days):
            continue
        when = match.group(3).replace(":", ".").lstrip("0")
        course = strip_links(cells[0])
        teachers = cells[4]
        blocks.append({
            "school": "MUNI", "time": when, "course": course, "room": "",
            "teacher": teachers, "start": start_minutes(when),
            "line": f"- **{when}** {course} — MUNI, {teachers}",
        })
    return blocks


def load_rozvrh() -> dict:
    if not ROZVRH.exists():
        die(f"chybí {ROZVRH.relative_to(VAULT)}")
    try:
        meta = yaml.safe_load(ROZVRH.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as error:
        die(f"{ROZVRH.name}: {error}")
    for key in ("semester", "verified_through"):
        if key not in meta:
            die(f"{ROZVRH.name} neobsahuje {key}")
    return meta


def schedule_for(day: date) -> dict:
    """Rozvrh na konkrétní den — jen když pro ten den opravdu platí.

    Vzorová tabulka z noty je platná jen v ověřeném týdnu; svátky, reading week
    a přesuny ji přebíjejí. Neověřený týden se zobrazí s upozorněním, ne potichu.
    """
    meta = load_rozvrh()
    first = as_date(meta["semester"]["from"], "Rozvrh.yaml")
    last = as_date(meta["semester"]["to"], "Rozvrh.yaml")
    verified_through = as_date(meta["verified_through"], "Rozvrh.yaml")
    label = f"{verified_through.day}. {verified_through.month}."
    if verified_through.year != day.year:
        label += f" {verified_through.year}"
    state = {"verified_through": verified_through.isoformat(), "verified_through_label": label,
             "verified": True, "reason": "", "blocks": []}

    if day < first:
        return {**state, "status": "mimo", "verified": False,
                "reason": f"semestr začíná {first.day}. {first.month}."}
    if day > last:
        return {**state, "status": "mimo", "verified": False,
                "reason": f"výuka skončila {last.day}. {last.month}."}

    for exception in meta.get("no_teaching") or []:
        low = as_date(exception["date"], "Rozvrh.yaml")
        high = as_date(exception.get("date_end") or exception["date"], "Rozvrh.yaml")
        if low <= day <= high:
            return {**state, "status": "volno",
                    "reason": str(exception.get("reason") or "volno")}

    weekday = day.weekday()
    for override in meta.get("overrides") or []:
        if as_date(override["date"], "Rozvrh.yaml") != day:
            continue
        if override.get("volno") or override.get("blocks") == []:
            return {**state, "status": "volno",
                    "reason": str(override.get("reason") or "výuka odpadá")}
        if override.get("teach_as"):
            weekday = CZ_DAY_INDEX[str(override["teach_as"]).lower()]

    blocks = sorted(pef_blocks(day, weekday, first) + muni_blocks(day), key=lambda block: block["start"])
    return {**state, "status": "standard", "blocks": blocks,
            "verified": day <= verified_through}


def collect(today: date) -> dict:
    events = load_events()
    codes = expand_codes(events)

    waiting: list[dict] = []
    next_steps: list[dict] = []
    for area, label, path in AREAS:
        if not path.exists():
            die(f"chybí stavová nota {path.relative_to(VAULT)}")
        found = sections(path)
        meta = frontmatter(path)
        verified = as_date(meta["verified"], str(path)) if meta.get("verified") else None
        for heading in WAITING_HEADINGS:
            waiting += [
                {"area": area, "line": normalize_bullet(line, codes)}
                for line in bullets(found.get(heading, ""))
                if not is_placeholder(line)
            ]
        for heading in NEXT_HEADINGS:
            text = paragraph(found.get(heading, ""))
            if text:
                if verified is None:
                    text += " (bez data ověření)"
                elif (today - verified).days >= STALE_DAYS:
                    text += (
                        f" (stav k {verified.day}. {verified.month}., "
                        f"{(today - verified).days} dní)"
                    )
                next_steps.append({"area": area, "label": label, "text": text})
                break

    # Propadlé: konec před dneškem a stav, který není hotový. Termín bez stavu
    # je kalendářní fakt (přednáška, reading week), ne nesplněný závazek.
    asked = {
        match.group(1)
        for item in waiting
        if (match := re.match(r"^- \*\*([^*]+)\*\*", item["line"]))
    }
    overdue = []
    for event in events:
        start = as_date(event["date"], "Termíny.yaml")
        end = as_date(event.get("date_end") or event["date"], "Termíny.yaml")
        code = str(event.get("course") or "").strip()
        if end >= today or not event.get("status") or is_done(event):
            continue
        if code and code in asked:
            continue
        overdue.append({"date": start.isoformat(), "course": code, "line": overdue_line(event)})

    def window(lo: date, hi: date) -> list[dict]:
        rows = []
        for event in events:
            start = as_date(event["date"], "Termíny.yaml")
            if lo <= start <= hi:
                rows.append({"date": start.isoformat(),
                             "course": str(event.get("course") or ""),
                             "line": deadline_line(event, today)})
        return sorted(rows, key=lambda row: row["date"])

    return {
        "date": today.isoformat(),
        "sources": [str(path.relative_to(VAULT)) for _, _, path in AREAS]
        + [str(path.relative_to(VAULT)) for path in SEMESTER_NOTES.values()]
        + [str(followups.PIPELINE.relative_to(VAULT))],
        "schedule": schedule_for(today),
        "overdue": overdue,
        "waiting": waiting,
        "followups": followups.brief_lines(today),
        "health": healthcheck.brief_lines(),
        "today_tomorrow": window(today, today + timedelta(days=2)),
        "week": window(today + timedelta(days=3), today + timedelta(days=9)),
        "next_steps": next_steps,
    }


def schedule_lines(schedule: dict) -> list[str]:
    if schedule["status"] == "volno":
        return [f"- Volno — {schedule['reason']}"]
    if schedule["status"] == "mimo":
        return [f"- Mimo výuku — {schedule['reason']}"]
    lines = [row["line"] for row in schedule["blocks"]] or ["Nic"]
    if not schedule["verified"]:
        lines.append(
            f"- ⚠ Neověřeno pro tento týden — rozvrh se mohl změnit "
            f"(ověřeno k {schedule['verified_through_label']})."
        )
    return lines


def render(data: dict, today: date, created: str) -> str:
    hot = ([row["line"] for row in data["overdue"]] + [row["line"] for row in data["waiting"]])[:HOT_LIMIT]

    def block(rows: list[str]) -> list[str]:
        return rows or ["Nic"]

    lines = [
        "---",
        "type: note",
        "status: active",
        f"created: {created}",
        f"updated: {today.isoformat()}",
        "lang: cs",
        "tags: [meta, daily]",
        "---",
        "",
        f"# Dnes — {CZ_DAYS[today.weekday()]} {today.day}. {today.month}.",
        "",
        "## Hoří",
        "",
        *block(hot),
        "",
        "## Follow-upy",
        "",
        *block(data["followups"]),
        "",
        "## Rozvrh",
        "",
        *schedule_lines(data["schedule"]),
        "",
        "## Dnes a zítra",
        "",
        *block([row["line"] for row in data["today_tomorrow"]]),
        "",
        "## Týden",
        "",
        *block([row["line"] for row in data["week"]]),
        "",
        "## Další krok",
        "",
        *block([f"- **{step['label']}:** {step['text']}" for step in data["next_steps"]]),
        "",
        "## Health",
        "",
        *block(data["health"]),
        "",
        FOOTER,
        "",
    ]
    return "\n".join(lines)


def frontmatter_value(text: str, key: str) -> str | None:
    head = text.partition("---")[2].partition("---")[0] if text.startswith("---") else ""
    match = re.search(rf"^{key}:\s*(\S+)\s*$", head, re.MULTILINE)
    return match.group(1) if match else None


def trailing_comments(text: str, today: date) -> list[str]:
    """Komentáře na konci Dnes.md (např. chybějící Telegram téma) přežijí přepis.

    Jen pro tentýž den: ráno se včerejší poznámky zahodí, ať se v notě nehromadí.
    """
    if frontmatter_value(text, "updated") != today.isoformat():
        return []
    keep: list[str] = []
    for line in reversed(text.splitlines()):
        stripped = line.strip()
        if not stripped:
            continue
        if not (stripped.startswith("<!--") and stripped.endswith("-->")):
            break
        if stripped == FOOTER:
            break
        if stripped not in keep:
            keep.append(stripped)
    return list(reversed(keep))


FOOTER = (
    "<!-- Přepisuje denní rutina každé ráno kolem 07:00. "
    "Neupravuj ručně — změny patří do Termíny.yaml nebo do stavových not. -->"
)


def publish(data: dict, today: date) -> tuple[str, str]:
    """Vrátí (brief.md, Dnes.md) přesně tak, jak mají vypadat."""
    old = DNES.read_text(encoding="utf-8") if DNES.exists() else ""
    created = frontmatter_value(old, "created") or today.isoformat()
    brief = render(data, today, today.isoformat())
    dnes = render(data, today, created).rstrip("\n")
    extra = trailing_comments(old, today)
    if extra:
        dnes += "\n\n" + "\n\n".join(extra)
    return brief, dnes + "\n"


def main() -> int:
    argv = sys.argv[1:]
    flags = {arg for arg in argv if arg.startswith("--")}
    rest = [arg for arg in argv if not arg.startswith("--")]
    unknown = flags - {"--publish", "--check"}
    if unknown:
        die(f"neznámý přepínač: {', '.join(sorted(unknown))}")
    if len(rest) > 1:
        die("nejvýš jedno datum")
    day = as_date(rest[0], "argument") if rest else date.today()
    is_today = day == date.today()

    data = collect(day)
    brief, dnes = publish(data, day)
    day_dir = CALENDAR / day.isoformat()
    brief_path, data_path = day_dir / "brief.md", day_dir / "data.json"
    payload = json.dumps(data, ensure_ascii=False, indent=2) + "\n"

    targets = [(brief_path, brief), (data_path, payload)]
    if is_today:
        targets.append((DNES, dnes))

    stale = [
        path
        for path, want in targets
        if not path.exists() or path.read_text(encoding="utf-8") != want
    ]

    if "--check" in flags:
        for path in stale:
            print(f"would update: {path.relative_to(VAULT)}")
        if not stale:
            print("nic ke změně")
        return 1 if stale else 0

    day_dir.mkdir(parents=True, exist_ok=True)
    for path, want in targets:
        if path in stale:
            if path == DNES and "--publish" not in flags:
                print("poznámka: Dnes.md se liší — spusť s --publish")
                continue
            path.write_text(want, encoding="utf-8")
            print(f"updated: {path.relative_to(VAULT)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
