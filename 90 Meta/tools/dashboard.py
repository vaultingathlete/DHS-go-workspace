#!/usr/bin/env python3
"""Jednostránkový dashboard ze `90 Meta/Termíny.yaml`, stavových not a Pipeline.yaml.

Použití:
    python3 "90 Meta/tools/dashboard.py"              # zapíše ../school-dashboard.html
    python3 "90 Meta/tools/dashboard.py" --open       # navíc ho otevře v prohlížeči
    python3 "90 Meta/tools/dashboard.py" --serve      # http://127.0.0.1:8765/ , render na každý request

Výstup leží vedle vaultu, ne v gitu — je odvozený a při každém běhu jiný.
V `--serve` režimu se stránka sama obnoví každých 60 s a server ji při každém
requestu vyrenderuje znovu, takže otevřený tab je vždy aktuální.
"""

from __future__ import annotations

import html
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover
    sys.exit("Chybí PyYAML. Doinstaluj: python3 -m pip install pyyaml")

import followups  # stejná složka; drží Pipeline.yaml

VAULT = Path(__file__).resolve().parents[2]
SOURCE = VAULT / "90 Meta" / "Termíny.yaml"
OUT = VAULT.parent / "school-dashboard.html"

STATE_NOTES = [
    VAULT / "20 Courses" / "Where we are - Courses.md",
    VAULT / "30 Writing" / "Where we are - Writing.md",
    VAULT / "40 Research" / "Where we are - Research.md",
    VAULT / "80 Career" / "Where we are - Career.md",
]

DAY_NAMES = ["pondělí", "úterý", "středa", "čtvrtek", "pátek", "sobota", "neděle"]
AREA_LABELS = {"courses": "Kurzy", "writing": "Texty", "research": "Výzkum", "career": "Kariéra"}


# ---------------------------------------------------------------- helpers

def esc(text: str) -> str:
    return html.escape(text, quote=False)


def inline(text: str) -> str:
    """Escaped text plus the three Markdown bits the vault actually uses."""
    out = esc(text)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]", r"<code>\1</code>", out)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    return out


def as_date(value) -> date:
    if isinstance(value, date):
        return value
    return date.fromisoformat(str(value))


def czech_date(day: date) -> str:
    return f"{day.day}. {day.month}."


def plural_cs(count: int, one: str, few: str, many: str) -> str:
    if count == 1:
        return one
    if 2 <= count <= 4:
        return few
    return many


def day_delta(day: date, today: date) -> str:
    diff = (day - today).days
    if diff == 0:
        return "dnes"
    if diff == 1:
        return "zítra"
    if diff == 2:
        return "pozítří"
    if diff < 0:
        n = abs(diff)
        return f"před {n} " + ("dnem" if n == 1 else "dny")
    return f"za {diff} " + plural_cs(diff, "den", "dny", "dní")


def range_label(event: dict) -> str:
    start = as_date(event["date"])
    if event.get("label"):
        return str(event["label"])
    if event.get("date_end"):
        end = as_date(event["date_end"])
        if (end.year, end.month) == (start.year, start.month):
            return f"{start.day}.–{end.day}. {start.month}."
        return f"{start.day}. {start.month}.–{end.day}. {end.month}."
    return czech_date(start)


DONE_STATUS = re.compile(r"proběh|odevzd|splněno|hotovo", re.I)


def is_done(event: dict) -> bool:
    return bool(DONE_STATUS.search(str(event.get("status", ""))))


def overdue(event: dict, today: date) -> bool:
    end = as_date(event.get("date_end") or event["date"])
    return end < today and bool(event.get("status")) and not is_done(event)


def urgency(event: dict, today: date) -> str:
    start = as_date(event["date"])
    if overdue(event, today):
        return "urgent"
    if start <= today + timedelta(days=5):
        return "soon"
    if start <= today + timedelta(days=14):
        return "week"
    return "later"


# ---------------------------------------------------------------- state notes

def parse_state(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    meta = {}
    if text.startswith("---\n"):
        head = text.split("---", 2)[1]
        for line in head.splitlines():
            if ":" in line and not line.startswith((" ", "\t")):
                key, value = line.split(":", 1)
                meta[key.strip()] = value.strip()
    area = meta.get("area") or path.stem.replace("Where we are - ", "").lower()

    waiting: list[str] = []
    next_step = ""
    section = ""
    for line in text.splitlines():
        if line.startswith("## "):
            section = line[3:].strip().lower()
            continue
        stripped = line.strip()
        if not stripped:
            continue
        if section in ("čeká na", "waiting on") and stripped.startswith("- "):
            waiting.append(stripped[2:].strip())
        elif section in ("další krok", "next") and not next_step:
            next_step = stripped
    return {"area": area, "waiting": waiting, "next": next_step}


# ---------------------------------------------------------------- render

def event_row(event: dict, today: date) -> str:
    level = urgency(event, today)
    start = as_date(event["date"])
    end = as_date(event.get("date_end") or event["date"])
    if start <= today <= end and start != end:
        delta = f"do {czech_date(end)}"
    else:
        delta = day_delta(start, today)
    code = event.get("course", "")
    semester = event.get("semester", "")
    tag = f'<span class="tag">{esc(semester)}</span>' if semester else ""
    note = f'<span class="note">{inline(str(event["status"]))}</span>' if event.get("status") else ""
    return (
        f'<li class="row {level}">'
        f'<div class="when"><span class="date">{esc(range_label(event))}</span>'
        f'<span class="delta">{esc(delta)}</span></div>'
        f'<div class="what">{inline(str(event["what"]))}{note}</div>'
        f'<div class="meta">{tag}{f"<code>{esc(code)}</code>" if code else ""}</div>'
        f"</li>"
    )


def build(today: date, live: bool = False) -> str:
    data = yaml.safe_load(SOURCE.read_text(encoding="utf-8")) or {}
    events = data.get("events") or []
    start = data.get("semester_start")
    updated = data.get("updated")

    week = f" · {(today - start).days // 7 + 1}. týden" if isinstance(start, date) else ""

    # Co potřebuje tebe: propadlé s nedořešeným stavem + blokované věci ze stavových not.
    overdue_events = [e for e in events if overdue(e, today)]
    states = [parse_state(p) for p in STATE_NOTES if p.exists()]
    waiting = [
        (s["area"], w)
        for s in states
        for w in s["waiting"]
        if not re.match(r"^nic\b", w, re.I)
    ]

    items = [event_row(e, today) for e in overdue_events]
    for area, text in waiting:
        label = AREA_LABELS.get(area, area)
        items.append(
            f'<li class="row blockrow"><div class="when"><span class="tag">{esc(label)}</span></div>'
            f'<div class="what">{inline(text)}</div><div class="meta"></div></li>'
        )
    for text in followups.brief_lines(today, limit=3):
        items.append(
            '<li class="row blockrow"><div class="when"><span class="tag">Follow-up</span></div>'
            f'<div class="what">{inline(text.removeprefix("- "))}</div><div class="meta"></div></li>'
        )
    top_count = len(items)
    top_visible = "".join(items[:4]) or '<li class="empty">Nic nehoří a žádný follow-up nečeká.</li>'
    hidden = items[4:]
    top_more = (
        f'<details class="more"><summary>a další {len(hidden)}</summary><ul>{"".join(hidden)}</ul></details>'
        if hidden
        else ""
    )

    upcoming = [e for e in events if not is_done(e) and as_date(e.get("date_end") or e["date"]) >= today]
    upcoming.sort(key=lambda e: (as_date(e["date"]), as_date(e.get("date_end") or e["date"])))
    lead = ""
    if upcoming:
        first = upcoming[0]
        lead = (
            '<p class="lead">Nejbližší: ' + inline(str(first["what"]))
            + f' · {esc(range_label(first))} · {esc(day_delta(as_date(first["date"]), today))}</p>'
        )
    next7 = [e for e in upcoming if as_date(e["date"]) <= today + timedelta(days=7)]
    next30 = [e for e in upcoming if today + timedelta(days=7) < as_date(e["date"]) <= today + timedelta(days=31)]
    later = [e for e in upcoming if as_date(e["date"]) > today + timedelta(days=31)]

    next7_html = "".join(event_row(e, today) for e in next7) or '<li class="empty">Týden je prázdný.</li>'

    timeline = ""
    for label, bucket in (("Příštích 30 dní", next30), ("Později", later)):
        if not bucket:
            continue
        rows = "".join(
            f'<li class="trow"><span class="tdate">{esc(range_label(e))}</span>'
            f'<span class="twhat">{inline(str(e["what"]))}</span>'
            f'<span class="tmeta">{esc(e.get("course", ""))}</span></li>'
            for e in bucket
        )
        timeline += f'<section class="block"><h2>{label}</h2><ul class="timeline">{rows}</ul></section>'

    next_html = "".join(
        f'<li class="nrow"><span class="tag">{esc(AREA_LABELS.get(s["area"], s["area"]))}</span><span>{inline(s["next"])}</span></li>'
        for s in states
        if s["next"]
    )
    next_section = (
        f'<section class="block"><h2>Další krok podle oblasti</h2><ul>{next_html}</ul></section>'
        if next_html
        else ""
    )

    if top_count == 0:
        badge = "Nic nehoří"
    elif top_count == 1:
        badge = "<b>1</b> věc čeká na tebe"
    elif top_count <= 4:
        badge = f"<b>{top_count}</b> věci čekají na tebe"
    else:
        badge = f"<b>{top_count}</b> věcí čeká na tebe"

    stamp = f"{updated.day}. {updated.month}. {updated.year}" if isinstance(updated, date) else "—"

    refresh = """<script>
  setTimeout(() => location.reload(), 60000);
</script>""" if live else ""

    return f"""<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Škola — co teď</title>
<style>
  :root {{
    --bg:#0f1116; --card:#171a21; --card2:#1d2129; --line:#272c36;
    --fg:#e8eaed; --dim:#9aa3b2; --faint:#6b7484;
    --red:#e5484d; --amber:#f2a03d; --blue:#4c9aff; --green:#46c08a;
  }}
  @media (prefers-color-scheme: light) {{
    :root {{ --bg:#f6f7f9; --card:#fff; --card2:#f0f2f5; --line:#e2e5ea;
             --fg:#16181d; --dim:#5b6472; --faint:#8b93a1; }}
  }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--fg);
         font:16px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
         padding:28px 20px 60px; }}
  .wrap {{ max-width:1080px; margin:0 auto; }}
  header {{ display:flex; align-items:flex-end; justify-content:space-between;
           gap:16px; flex-wrap:wrap; margin-bottom:26px; }}
  h1 {{ font-size:26px; margin:0; letter-spacing:-.02em; }}
  .sub {{ color:var(--dim); margin:2px 0 0; font-size:14px; }}
  .badge {{ background:var(--card2); border:1px solid var(--line); border-radius:999px;
           padding:8px 16px; font-size:14px; color:var(--dim); }}
  .badge b {{ color:var(--fg); font-size:16px; }}
  h2 {{ font-size:12.5px; text-transform:uppercase; letter-spacing:.09em;
        color:var(--faint); margin:0 0 10px; font-weight:600; }}
  section.block {{ margin-bottom:30px; }}
  ul {{ list-style:none; margin:0; padding:0; }}

  .row {{ display:grid; grid-template-columns:150px 1fr auto; gap:14px;
          align-items:baseline; background:var(--card); border:1px solid var(--line);
          border-left:3px solid var(--faint); border-radius:10px;
          padding:13px 16px; margin-bottom:8px; }}
  .row.urgent {{ border-left-color:var(--red); }}
  .row.soon   {{ border-left-color:var(--amber); }}
  .row.week   {{ border-left-color:var(--blue); }}
  .row.blockrow {{ border-left-color:var(--amber); }}
  .when {{ display:flex; flex-direction:column; gap:1px; align-items:flex-start; }}
  .date {{ font-variant-numeric:tabular-nums; font-weight:600; font-size:14px; }}
  .delta {{ color:var(--faint); font-size:12px; }}
  .row.urgent .delta {{ color:var(--red); font-weight:600; }}
  .what {{ font-size:15px; }}
  .note {{ color:var(--amber); font-size:13px; display:block; margin-top:2px; }}
  .meta {{ display:flex; gap:6px; align-items:center; justify-content:flex-end; }}
  .tag {{ font-size:11px; letter-spacing:.04em; text-transform:uppercase;
          color:var(--dim); background:var(--card2); border:1px solid var(--line);
          border-radius:999px; padding:2px 8px; white-space:nowrap; }}
  code {{ font:12.5px/1 ui-monospace,SFMono-Regular,Menlo,monospace;
          color:var(--dim); background:var(--card2); border-radius:5px; padding:2px 5px; }}

  .cols {{ display:grid; grid-template-columns:1fr; gap:0; }}
  @media (max-width:760px) {{
    .row {{ grid-template-columns:1fr; gap:6px; }}
    .meta {{ justify-content:flex-start; }}
    .timeline .trow {{ grid-template-columns:1fr; gap:2px; padding:9px 0 9px 16px; }}
    .timeline .trow::before {{ top:17px; }}
    .timeline .trow .tdate {{ font-size:12.5px; }}
  }}

  .nrow {{ display:flex; gap:10px; align-items:baseline;
           background:var(--card); border:1px solid var(--line);
           border-radius:10px; padding:11px 14px; margin-bottom:8px;
           font-size:14.5px; border-left:3px solid var(--green); }}

  .timeline {{ border-left:1px solid var(--line); margin-left:6px; }}
  .trow {{ display:grid; grid-template-columns:150px 1fr auto; gap:12px;
           padding:7px 0 7px 16px; font-size:14px; position:relative; }}
  .trow::before {{ content:""; position:absolute; left:-3.5px; top:15px;
                   width:6px; height:6px; border-radius:50%; background:var(--line); }}
  .tdate {{ color:var(--dim); font-variant-numeric:tabular-nums; }}
  .tmeta {{ color:var(--faint); font-size:12.5px; }}
  .empty {{ color:var(--faint); font-style:italic; padding:10px 2px; }}
  .lead {{ color:var(--dim); margin:-12px 0 26px; font-size:15px; }}
  .lead strong {{ color:var(--fg); }}
  details.more {{ margin-top:2px; }}
  details.more summary {{ cursor:pointer; color:var(--dim); font-size:13.5px;
                           padding:7px 2px; list-style-position:inside; }}
  details.more summary:hover {{ color:var(--fg); }}
  details.more ul {{ margin-top:8px; }}
  footer {{ margin-top:34px; padding-top:14px; border-top:1px solid var(--line);
            color:var(--faint); font-size:12.5px; display:flex;
            justify-content:space-between; gap:12px; flex-wrap:wrap; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>Škola</h1>
      <p class="sub">{DAY_NAMES[today.weekday()]} {today.day}. {today.month}. {today.year}{week}</p>
    </div>
    <div class="badge">{badge}</div>
  </header>
  {lead}

  <section class="block">
    <h2>Potřebuje tebe</h2>
    <ul>{top_visible}</ul>
    {top_more}
  </section>

  <section class="block">
    <h2>Nejbližších 7 dní</h2>
    <ul>{next7_html}</ul>
  </section>

  {timeline}

  {next_section}

  <footer>
    <span>z <code>90 Meta/Termíny.yaml</code> a stavových not · aktualizováno {stamp}</span>
    <span><code>python3 "90 Meta/tools/dashboard.py"</code></span>
  </footer>
</div>
{refresh}
</body>
</html>
"""


def serve(port: int) -> int:
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802
            if self.path.split("?")[0] not in ("/", "/index.html"):
                self.send_error(404)
                return
            body = build(date.today(), live=True).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    with ThreadingHTTPServer(("127.0.0.1", port), Handler) as httpd:
        print(f"http://127.0.0.1:{port}/", flush=True)
        httpd.serve_forever()
    return 0


def main() -> int:
    for path in STATE_NOTES:
        if not path.exists():
            continue
        state = parse_state(path)
        if not state["waiting"] and not state["next"]:
            print(f"warning: {path.name} nemá sekci Čeká na ani Další krok", file=sys.stderr)
    if "--serve" in sys.argv[1:]:
        port = 8765
        if "--port" in sys.argv[1:]:
            port = int(sys.argv[sys.argv.index("--port") + 1])
        return serve(port)

    today = date.today()
    OUT.write_text(build(today), encoding="utf-8")
    print(f"written: {OUT}")
    if "--open" in sys.argv[1:]:
        subprocess.run(["xdg-open", str(OUT)], check=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
