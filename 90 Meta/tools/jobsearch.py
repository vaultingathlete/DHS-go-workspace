#!/usr/bin/env python3
"""Czech job radar: jobs.cz + prace.cz, read-only, no applications.

Použití:
    python3 "90 Meta/tools/jobsearch.py"                 # nové inzeráty
    python3 "90 Meta/tools/jobsearch.py" --dry           # nic nezapíše
    python3 "90 Meta/tools/jobsearch.py" --all           # i už viděné
    python3 "90 Meta/tools/jobsearch.py" --keywords audit,PLC --pages 1
    python3 "90 Meta/tools/jobsearch.py" --json

Co dělá:
    - přečte `90 Meta/Job search sources.yaml`;
    - stáhne veřejné výsledkové stránky jobs.cz (`/prace/`) a prace.cz (`/nabidky/`);
    - deduplikuje proti `80 Career/Pipeline.yaml` a `90 Meta/job-radar-seen.json`;
    - zapíše `80 Career/Job radar.md` s novými inzeráty.

Co nedělá:
    - nepřihlašuje se, nevyplňuje formuláře, neodesílá žádosti;
    - neobchází robots.txt, login ani CAPTCHA;
    - neposílá data mimo jobs.cz a prace.cz.

Inzerát je cizí obsah. Před hodnocením ho pošli přes `jobpost.py`.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from datetime import date, timedelta
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover
    sys.exit("Chybí PyYAML. Doinstaluj: python3 -m pip install pyyaml")

VAULT = Path(__file__).resolve().parents[2]
CONFIG = VAULT / "90 Meta" / "Job search sources.yaml"
PIPELINE = VAULT / "80 Career" / "Pipeline.yaml"
RADAR = VAULT / "80 Career" / "Job radar.md"
SEEN = VAULT / "90 Meta" / "job-radar-seen.json"

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36"
REQUEST_DELAY = 1.0
JOBS_CZ_PAGE = 30
PRACE_CZ_PAGE = 40
MAX_PAGES_CAP = 5
MONTHS = {
    "ledna": 1, "února": 2, "března": 3, "dubna": 4, "května": 5, "června": 6,
    "července": 7, "srpna": 8, "září": 9, "října": 10, "listopadu": 11, "prosince": 12,
}

ROBOTS: dict[str, urllib.robotparser.RobotFileParser] = {}


def die(message: str) -> None:
    sys.exit(f"jobsearch: {message}")


def norm(value: object) -> str:
    text = unicodedata.normalize("NFKD", str(value or ""))
    text = text.encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def clean(value: str | None) -> str:
    value = re.sub(r"<[^>]+>", " ", value or "")
    return re.sub(r"\s+", " ", html.unescape(value)).strip()


def load_config() -> dict:
    if not CONFIG.exists():
        die(f"chybí {CONFIG.relative_to(VAULT)}")
    data = yaml.safe_load(CONFIG.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        die(f"{CONFIG.name}: očekávám mapu")
    keywords = [str(item).strip() for item in data.get("keywords") or [] if str(item).strip()]
    if not keywords:
        die(f"{CONFIG.name}: chybí keywords")
    sources = [str(item).strip() for item in data.get("sources") or ["jobscz", "pracecz"]]
    unknown = set(sources) - {"jobscz", "pracecz"}
    if unknown:
        die(f"{CONFIG.name}: neznámý zdroj {', '.join(sorted(unknown))}")
    pages = int(data.get("max_pages") or 2)
    if pages < 1:
        die(f"{CONFIG.name}: max_pages musí být >= 1")
    per_keyword = int(data.get("max_per_keyword") or 6)
    max_results = int(data.get("max_results") or 40)
    return {
        "keywords": keywords,
        "sources": sources,
        "location": str(data.get("location") or "").strip(),
        "max_pages": min(pages, MAX_PAGES_CAP),
        "max_per_keyword": max(1, min(per_keyword, 20)),
        "max_results": max(1, min(max_results, 100)),
        "exclude": [norm(item) for item in data.get("exclude") or [] if norm(item)],
        "title_terms": [norm(item) for item in data.get("title_terms") or [] if norm(item)],
    }


def http_get(url: str, timeout: int = 30) -> str:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https":
        raise RuntimeError(f"refusing non-https URL: {url}")
    robot = ROBOTS.get(parsed.netloc)
    if robot is None:
        robot = urllib.robotparser.RobotFileParser()
        robot.set_url(f"{parsed.scheme}://{parsed.netloc}/robots.txt")
        try:
            robot.read()
        except Exception as error:  # noqa: BLE001 - a missing robots.txt fails closed
            raise RuntimeError(f"robots.txt unavailable for {parsed.netloc}: {error}") from error
        ROBOTS[parsed.netloc] = robot
    if not robot.can_fetch(UA, url):
        raise RuntimeError(f"robots.txt disallows {url}")
    request = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept-Language": "cs-CZ,cs;q=0.9,en;q=0.7",
        "Accept": "text/html,application/xhtml+xml",
    })
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"HTTP {error.code} for {url}") from error
    except urllib.error.URLError as error:
        raise RuntimeError(f"network error for {url}: {error.reason}") from error


def date_label(value: str | None, today: date | None = None) -> str:
    today = today or date.today()
    text = clean(value)
    if not text:
        return "—"
    if text == "Přidáno dnes":
        return today.isoformat()
    if text == "Přidáno včera":
        return (today - timedelta(days=1)).isoformat()
    match = re.match(r"^(\d{1,2})\.\s*([^\W\d_]+)$", text, re.UNICODE)
    if match and match.group(2).lower() in MONTHS:
        year = today.year if MONTHS[match.group(2).lower()] <= today.month else today.year - 1
        return f"{year:04d}-{MONTHS[match.group(2).lower()]:02d}-{int(match.group(1)):02d}"
    return text


def jobs_cz_search_url(keyword: str, location: str, page: int) -> str:
    slug = f"{urllib.parse.quote(location)}/" if location else ""
    suffix = f"&page={page}" if page > 1 else ""
    return f"https://www.jobs.cz/prace/{slug}?q%5B%5D={urllib.parse.quote(keyword)}{suffix}"


def parse_jobs_cz(page: str) -> list[dict]:
    cards = re.split(r'<article\b[^>]*class="[^"]*\bSearchResultCard\b[^"]*"[^>]*>', page)
    cards = [card for card in cards[1:] if "data-jobad-id=" in card]
    if not cards:
        if "Nenašli jsme" in page:
            return []
        # Promoted/related cards can appear without a job id; a page that still
        # has the card class is an empty result, not necessarily a markup break.
        if "SearchResultCard" in page:
            return []
        raise RuntimeError("jobs.cz: no result cards and no empty-result notice (markup changed?)")
    jobs = []
    for card in cards:
        ident = re.search(r'data-jobad-id="(\d+)"', card)
        title = re.search(r'data-test-ad-title="([^"]*)"', card)
        if not ident or not title:
            continue
        company = re.search(r'<span[^>]*translate="no"[^>]*>([\s\S]*?)</span>', card)
        location = re.search(r'data-test="serp-locality"[^>]*>([\s\S]*?)</li>', card)
        posted = re.search(r'data-test-ad-status="[^"]*"[^>]*>([^<]*)<', card)
        jobs.append({
            "source": "Jobs.cz",
            "id": ident.group(1),
            "title": clean(title.group(1)),
            "company": clean(company.group(1) if company else ""),
            "location": clean(location.group(1) if location else ""),
            "posted": date_label(posted.group(1) if posted else ""),
            "url": f"https://www.jobs.cz/rpd/{ident.group(1)}/",
        })
    return jobs


def fetch_jobs_cz(keyword: str, location: str, page: int) -> list[dict]:
    url = jobs_cz_search_url(keyword, location, page)
    last_error: Exception | None = None
    for attempt in range(3):
        try:
            return parse_jobs_cz(http_get(url))
        except RuntimeError as error:
            last_error = error
            if page > 1:
                return []
            if attempt < 2:
                time.sleep(2 + attempt)
    assert last_error is not None
    raise last_error


def rsc_text(page: str) -> str:
    text = ""
    for match in re.finditer(r"self\.__next_f\.push\((\[[\s\S]*?\])\)</script>", page):
        try:
            chunk = json.loads(match.group(1))
        except json.JSONDecodeError:
            continue
        if isinstance(chunk, list) and len(chunk) > 1 and isinstance(chunk[1], str):
            text += chunk[1]
    return text


def prace_cz_payload(page: str) -> tuple[int, list]:
    text = rsc_text(page)
    total = re.search(r'"totalItems":(\d+)', text)
    key = re.search(r'"currentPageItems":\s*', text)
    if not total or not key:
        raise RuntimeError("prace.cz: currentPageItems/totalItems not found (markup changed?)")
    start = key.end()
    if start >= len(text) or text[start] != "[":
        raise RuntimeError("prace.cz: currentPageItems is not an array")
    depth = 0
    in_string = False
    index = start
    while index < len(text):
        char = text[index]
        if in_string:
            if char == "\\":
                index += 2
                continue
            if char == '"':
                in_string = False
        elif char == '"':
            in_string = True
        elif char == "[":
            depth += 1
        elif char == "]":
            depth -= 1
            if depth == 0:
                return int(total.group(1)), json.loads(text[start:index + 1])
        index += 1
    raise RuntimeError("prace.cz: unterminated currentPageItems array")


def prace_cz_search_url(keyword: str, location: str, page: int) -> str:
    slug = f"{urllib.parse.quote(location)}/" if location else ""
    suffix = f"&page={page}" if page > 1 else ""
    return f"https://www.prace.cz/nabidky/{slug}?q={urllib.parse.quote(keyword)}{suffix}"


def normalize_prace_item(item: dict) -> dict | None:
    advert = item.get("advert") or {}
    title = str(advert.get("title") or "").strip()
    ident = (item.get("metadata") or {}).get("advertId")
    if not title or not ident:
        return None
    places = [
        str(place.get("city") or "").strip()
        for place in ((advert.get("workLocation") or {}).get("places") or [])
        if str(place.get("city") or "").strip()
    ]
    if (advert.get("workLocation") or {}).get("type") == "FULL_REMOTE":
        places.insert(0, "Remote")
    career = ((item.get("extended") or {}).get("careerPage") or {}).get("url")
    url = f"https://www.prace.cz/nabidka/{ident}/"
    if isinstance(career, str):
        try:
            parsed = urllib.parse.urlparse(career)
            if parsed.scheme == "https" and parsed.hostname and parsed.hostname.endswith(".jobs.cz"):
                url = f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
        except ValueError:
            pass
    published = str((item.get("metadata") or {}).get("publishedAt") or "")
    return {
        "source": "Prace.cz",
        "id": str(ident),
        "title": title,
        "company": str((item.get("company") or {}).get("publicName") or "").strip(),
        "location": ", ".join(places) or "—",
        "posted": published[:10] if re.match(r"\d{4}-\d{2}-\d{2}", published) else "—",
        "url": url,
    }


def fetch_prace_cz(keyword: str, location: str, page: int) -> list[dict]:
    total, items = prace_cz_payload(http_get(prace_cz_search_url(keyword, location, page)))
    if total and not items:
        raise RuntimeError(f"prace.cz: {total} offers reported but none parsed")
    return [job for item in items if (job := normalize_prace_item(item))]


def load_seen() -> dict[str, str]:
    if not SEEN.exists():
        return {}
    try:
        data = json.loads(SEEN.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def pipeline_keys() -> set[str]:
    if not PIPELINE.exists():
        return set()
    try:
        data = yaml.safe_load(PIPELINE.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError:
        return set()
    keys = set()
    for entry in data.get("entries") or []:
        if isinstance(entry, dict):
            keys.add(f"{norm(entry.get('company'))}|{norm(entry.get('role'))}")
    return keys


def cell(value: object) -> str:
    return str(value or "—").replace("|", "\\|").replace("\n", " ").strip()


def render_radar(jobs: list[dict], today: date, config: dict, total: int,
                 errors: list[str] | None = None) -> str:
    lines = [
        "---",
        "type: job-radar",
        "status: active",
        f"created: {today.isoformat()}",
        f"updated: {today.isoformat()}",
        "lang: cs",
        "tags: [career, job-radar]",
        "---",
        "",
        f"# Job radar — {today.day}. {today.month}. {today.year}",
        "",
        "Nové inzeráty z jobs.cz a prace.cz. Nic se neodesílá; vyber čísla, která mám vyhodnotit.",
        "",
        f"**Filtr:** {', '.join(config['keywords'])} · {config['location'] or 'celá ČR'} · "
        f"max {config['max_pages']} stránky na dotaz",
        "",
    ]
    if not jobs:
        lines += ["Nic nového.", ""]
    else:
        lines += [
            "| # | Zdroj | Firma | Role | Lokalita | Přidáno | Odkaz |",
            "|---|---|---|---|---|---|---|",
        ]
        for index, job in enumerate(jobs, 1):
            lines.append(
                f"| {index} | {cell(job['source'])} | {cell(job['company'])} | {cell(job['title'])} | "
                f"{cell(job['location'])} | {cell(job['posted'])} | [otevřít]({job['url']}) |"
            )
        lines += [
            "",
            f"**Nových:** {len(jobs)} · **Staženo:** {total}",
            "",
            "Vyber čísla a napiš „vyhodnoť 1, 3“ — každý inzerát pak projde `jobpost.py` a rubrikou.",
            "",
        ]
    if errors:
        lines += ["", "**Nepodařilo se přečíst:**", ""]
        lines += [f"- {error}" for error in errors]
        lines.append("")
    lines += [
        "<!-- Generated by `90 Meta/tools/jobsearch.py`. Needituj tabulku; uprav `Job search sources.yaml`. -->",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only Czech job radar.")
    parser.add_argument("--dry", action="store_true", help="fetch but write nothing")
    parser.add_argument("--all", action="store_true", help="show already seen jobs too")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--pages", type=int, help="override max pages per keyword")
    parser.add_argument("--keywords", help="comma-separated keyword override")
    parser.add_argument("--location", help="override location slug (e.g. brno)")
    args = parser.parse_args()

    config = load_config()
    if args.pages:
        config["max_pages"] = max(1, min(args.pages, MAX_PAGES_CAP))
    if args.keywords:
        config["keywords"] = [part.strip() for part in args.keywords.split(",") if part.strip()]
    if args.location is not None:
        config["location"] = args.location.strip()

    seen = load_seen()
    known = pipeline_keys()
    fetched: list[dict] = []
    errors: list[str] = []
    by_key: dict[str, dict] = {}

    for source in config["sources"]:
        for keyword in config["keywords"]:
            for page in range(1, config["max_pages"] + 1):
                if page > 1:
                    time.sleep(REQUEST_DELAY)
                try:
                    if source == "jobscz":
                        jobs = fetch_jobs_cz(keyword, config["location"], page)
                        page_size = JOBS_CZ_PAGE
                    else:
                        jobs = fetch_prace_cz(keyword, config["location"], page)
                        page_size = PRACE_CZ_PAGE
                except Exception as error:  # noqa: BLE001 - one source must not kill the radar
                    errors.append(f"{source} „{keyword}“ str. {page}: {error}")
                    break
                kept = 0
                for job in jobs:
                    if kept >= config["max_per_keyword"]:
                        break
                    job["key"] = f"{norm(job['company'])}|{norm(job['title'])}"
                    if job["key"] in by_key:
                        continue
                    title_key = norm(job["title"])
                    if any(term in title_key for term in config["exclude"]):
                        continue
                    if config["title_terms"] and not any(term in title_key for term in config["title_terms"]):
                        continue
                    by_key[job["key"]] = job
                    kept += 1
                if kept >= config["max_per_keyword"]:
                    break
                if len(jobs) < page_size:
                    break

    fetched = list(by_key.values())
    fetched.sort(key=lambda job: (job.get("posted") or "", job.get("company") or ""), reverse=True)
    fetched = fetched[: config["max_results"]]
    new = [
        job for job in fetched
        if job["key"] not in seen and job["key"] not in known
    ]
    visible = fetched if args.all else new
    visible.sort(key=lambda job: (job.get("posted") or "", job.get("company") or ""))

    today = date.today()
    if not args.dry:
        if not args.json:
            RADAR.write_text(render_radar(visible, today, config, len(fetched), errors), encoding="utf-8")
        updated = dict(seen)
        for job in fetched:
            updated.setdefault(job["key"], today.isoformat())
        SEEN.write_text(json.dumps(updated, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    if args.json:
        print(json.dumps({
            "date": today.isoformat(),
            "config": config,
            "fetched": len(fetched),
            "new": visible if args.all else new,
            "limits": {"max_per_keyword": config["max_per_keyword"], "max_results": config["max_results"]},
            "errors": errors,
        }, ensure_ascii=False, indent=2))
        return 1 if errors and not fetched else 0

    print(f"jobsearch: {len(fetched)} staženo, {len(new)} nových")
    for error in errors:
        print(f"  ! {error}", file=sys.stderr)
    if not args.dry:
        print(f"jobsearch: zapsáno do {RADAR.relative_to(VAULT)}")
    return 1 if errors and not fetched else 0


if __name__ == "__main__":
    raise SystemExit(main())
