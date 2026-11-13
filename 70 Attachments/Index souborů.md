---
type: moc
status: active
created: 2026-10-31
updated: 2026-10-31
lang: cs
tags: [attachments, index]
---

# Index souborů

Materiály k výuce. `unsorted/` bylo roztříděno 31. 10. 2026 — 90 souborů, zařazeno podle obsahu souboru, ne podle názvu.

## Co kde je

| Předmět | Souborů | Pokrytí |
|---|---|---|
| EBC-ST | 32 | P01–P08, P10, C01–C09, sbírky, vzorce · P09, P11, P12 ještě nevyšly |
| EBC-DS | 20 | P01–P08 + příklady a zadání cvičení · P09–P12 (DPH, selektivní daně, teorie) ještě nevyšly |
| EBC-MA | 19 | P01–P06, C01–C03, C08, tutoriály, zadání úkolu |
| EBC-AZD | 15 | P01–P05, P07, C01–C05, případová studie |
| EBC-FU | 8 | P01–P08, sloučené po blocích · akce (EY, BDO, PwC) v `_akce` |
| EBA-OA | 13 | sylabus, hodnocení, prezentace, reading week (Grochal), cvičení 1–3 |
| `_akce` | 4 | BDO, PwC, EY — mimo výuku |

Odkazy na jednotlivé soubory jsou v notách předmětů v `20 Courses`, sekce **Materiály**.

## Jak jsou pojmenované

`<KÓD> - <typ> - <téma>`, například `DS - P03 - Daň z příjmů fyzických osob I.pdf`.

| Značka | Význam |
|---|---|
| `P01` | přednáška |
| `C01` | cvičení |
| `A` | administrativa: sylabus, pokyny, harmonogram |
| `Sbírka`, `Vzorce`, `Cvičebnice` | procvičování |

U Daňové soustavy čísla odpovídají oficiálnímu programu přednášek (13 týdnů). U ostatních předmětů číslu, které uvedl sám soubor. Kde se obojí rozcházelo, vyhrál obsah souboru — proto má DS dvě `P07`.

## Mimo výuku

| Akce | Kdy | Kde |
|---|---|---|
| BDO — 1000 tváří daňového poradce | 14. 10. 2026, 15:00 | design lab, budova F10 |
| BDO — AI novinky v účtu a daních | 25. 11. 2026, 15:00 | design lab, budova F10 |
| PwC — Auditní akademie | středy od 15:00 | budova Q, učebna 28 |

## Doplněno z IS (2026-11-13)

Staženo přes `node .tools/is-scrape.mjs --write` z dok_serveru: 36 souborů, duplicity přeskočeny podle SHA-256, HTML stránky přeskočeny. Názvy sjednoceny do `<KÓD> - <typ> - <téma>`; kde se číslování IS rozchází s obsahem, zůstalo číslo z IS (platí pravidlo výše). Dvě BDO přednášky a PwC leaflet už v `_akce` byly — smazány jako duplicity, EY workshop přesunut.

## Otevřené věci

- `70 Attachments/unsorted/OA_2026-2027_evaluation.pdf` — soubor zůstal na místě, protože ho drží zámek (otevřený prohlížeč?). Kopie už je v `EBA-OA/`. Až ho zavřeš, složku `unsorted` smaž.
- `99 Trash/2026-10-31 - duplicity/` — jeden duplikát Reading weeku z Makroekonomie, obsahově shodný s originálem.
