---
type: note
status: active
created: 2026-11-16
updated: 2026-11-16
lang: cs
tags: [meta, calendar]
---

# calendar

Jedna složka = jeden den, `YYYY-MM-DD`. Sem denní rutina ukládá, z čeho přehled postavila — a co z toho vzniklo.

## Co je ve složce dne

| Soubor | Co to je |
|---|---|
| `brief.md` | přehled dne — stejné čtyři sekce jako [[Dnes]] |
| `data.json` | vstupy: propadlé termíny, „Čeká na", okna `Dnes a zítra` a `Týden`, „Další krok" |

`Dnes.md` je publikovaná kopie nejnovějšího `brief.md`; historie dnů zůstává tady.

## Jak to vzniká

    python3 "90 Meta/tools/brief.py"                 # dnešní den
    python3 "90 Meta/tools/brief.py" 2026-11-16      # konkrétní den
    python3 "90 Meta/tools/brief.py" --publish       # navíc přepíše Dnes.md
    python3 "90 Meta/tools/brief.py" --check         # 1 = složka nebo Dnes.md nesedí

## Odkud se bere

- `90 Meta/Termíny.yaml` — okna `Dnes a zítra` (dnešek až +2 dny) a `Týden` (dalších 7 dní). Do `Hoří` jde propadlý termín jen tehdy, když má `status` a ten není hotový (`proběhl`, `hotovo`, `splněno`, `odevzdáno`). Termín bez stavu je kalendářní fakt, ne závazek; `status: "odevzdáno 15. 11."` je způsob, jak termín přestane hořet.
- `Where we are - <Oblast>.md` — odrážky sekce „Čeká na" (`Waiting on`) a text „Další krok" (`Next`). Zkratka v odrážce (`**ST**`) se rozepíše na plný kód, když je jednoznačná.
- `Hoří` má strop 5 řádků; co se nevejde, zůstává ve stavových notách.

## Jak to měnit

`brief.md` ani `data.json` se needitují ručně — přepíše je příští běh. Mění se vstup: `Termíny.yaml` nebo stavová nota. Staré dny se nepřepisují ani nemažou; jsou to důkazy, co se ten den vědělo.

## Telegram

`Dnes.md` nese na konci komentáře o tom, co se nepovedlo — typicky `<!-- Telegram: topic "Denní přehled" chybí -->`. `brief.py` je při přepisu zachová jen pro tentýž den a bez duplicit; ráno zmizí, aby se v notě nehromadily. Doručení a zakládání topicu řeší `90 Meta/tools/dnes.py` (běží z timeru, ne z chatu).
