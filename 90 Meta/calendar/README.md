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
| `brief.md` | přehled dne — stejné sekce jako [[Dnes]] |
| `data.json` | vstupy: rozvrh dne, propadlé termíny, „Čeká na", okna `Dnes a zítra` a `Týden`, „Další krok" |

`Dnes.md` je publikovaná kopie nejnovějšího `brief.md`; historie dnů zůstává tady.

## Jak to vzniká

    python3 "90 Meta/tools/brief.py"                 # dnešní den
    python3 "90 Meta/tools/brief.py" 2026-11-16      # konkrétní den
    python3 "90 Meta/tools/brief.py" --publish       # navíc přepíše Dnes.md
    python3 "90 Meta/tools/brief.py" --check         # 1 = složka nebo Dnes.md nesedí

## Odkud se bere

- `90 Meta/Termíny.yaml` — okna `Dnes a zítra` (dnešek až +2 dny) a `Týden` (dalších 7 dní). Do `Hoří` jde propadlý termín jen tehdy, když má `status` a ten není hotový (`proběhl`, `hotovo`, `splněno`, `odevzdáno`). Termín bez stavu je kalendářní fakt, ne závazek; `status: "odevzdáno 15. 11."` je způsob, jak termín přestane hořet.
- `Where we are - <Oblast>.md` — odrážky sekce „Čeká na" (`Waiting on`) a text „Další krok" (`Next`). Zkratka v odrážce (`**ST**`) se rozepíše na plný kód, když je jednoznačná.
- `10 Semesters/S3 - ZS 2026-27.md` — tabulka `## Rozvrh` (Po–Pá, bloky s časem, místností a vyučujícím).
- `10 Semesters/MU S1 - ZS 2026-27.md` — sloupec `Rozvrh` v tabulce `## Předměty`: výuka v pátek, jednou za měsíc, s konkrétními daty. Den se do briefu dostane jen tehdy, když v seznamu datum opravdu je.
- Rozvrh se **nepíše ručně do briefu** — čte se z těch tabulek. Když se formát tabulky změní, `brief.py` spadne nahlas, místo aby rozvrh tiše vynechal.

## Kdy rozvrh platí

Tabulka v semestrální notě je **vzor, ne kalendář**. Každý týden se může lišit — svátek, reading week, přesun bloku, zkouškové. Co platí, drží `90 Meta/Rozvrh.yaml`:

- `semester.from/to` — mimo rozsah brief píše `Mimo výuku` a důvod.
- `no_teaching` — svátky a reading week; den dostane `Volno — důvod`.
- `overrides` — jednorázová změna dne: `teach_as: "Po"` (učí se podle pondělí), `volno: true`, nebo vlastní `blocks`; `reason` se ukáže v přehledu.
- `verified_through` — poslední den, do kterého je vzor ověřený. Pozdější den se ukáže, ale s řádkem `⚠ Neověřeno pro tento týden`; kdo týden ověří v IS/UIS, posune tohle datum a `updated`.

Když se do `no_teaching` nebo `overrides` přidá den, není to ruční zásah do přehledu — je to vstup, ze kterého se příště počítá.
- `Hoří` má strop 5 řádků; co se nevejde, zůstává ve stavových notách.

## Jak to měnit

`brief.md` ani `data.json` se needitují ručně — přepíše je příští běh. Mění se vstup: `Termíny.yaml` nebo stavová nota. Staré dny se nepřepisují ani nemažou; jsou to důkazy, co se ten den vědělo.

## Telegram

`dnes.py` posílá nejvýš jednou denně — stav je vedle vaultu v `.tools/cache/dnes-sent.json`; ruční běh navíc pošle další kopii jen s `--force`.

`Dnes.md` nese na konci komentáře o tom, co se nepovedlo — typicky `<!-- Telegram: topic "Denní přehled" chybí -->`. `brief.py` je při přepisu zachová jen pro tentýž den a bez duplicit; ráno zmizí, aby se v notě nehromadily. Doručení a zakládání topicu řeší `90 Meta/tools/dnes.py` (běží z timeru, ne z chatu).
