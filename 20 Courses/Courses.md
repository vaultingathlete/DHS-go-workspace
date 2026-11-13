---
type: moc
status: active
created: 2026-10-31
updated: 2026-10-31
lang: cs
tags: [moc, courses]
---

# Courses

Jeden předmět = jedna složka `20 Courses/<KÓD>/` + stejnojmenná nota. Kód piš přesně tak, jak ho píše škola.

## Aktuální — ZS 2026/27 ([[S3 - ZS 2026-27]])

| Kód | Předmět | Kr. | Ukončení | Garant |
|---|---|---|---|---|
| [[EBC-MA]] | Makroekonomie 1 | 6 | zk | Rozmahel |
| [[EBC-ST]] | Statistika | 6 | zk | Blašková |
| [[EBC-AZD]] | Automatické zpracování dat | 5 | zk | Turčínek |
| [[EBC-DS]] | Daňová soustava | 5 | zk | Otavová |
| [[EBC-FU]] | Finanční účetnictví 1 | 5 | zk | Andrlík |
| [[EBA-OA]] | Obchodní angličtina | 3 | zk | Jeřábková |
| | **celkem** | **30** | | |

## Druhé studium — FF MU ([[MU S1 - ZS 2026-27]], ZS 2026/27)

| Kód | Předmět | Kr. | Ukončení | Garant |
|---|---|---|---|---|
| [[PHK0001]] | Filozofie pro posluchače nefilozofických oborů | 4 | zk | Petrželka |
| [[SUSK_01]] | Úvod do uměnovědných studií | 6 | zk | Bek |
| [[SUSK_04]] | Úvod do estetiky a obecné teorie umění | 6 | zk | Cseres |
| [[TIM_BK_001]] | Úvod do studia interaktivních médií I | 5 | zk | Macek |
| [[TIM_BK_003]] | Proseminář_umění interaktivních médií I | 5 | zk | Flašar |
| | **celkem** | **26** | | |

MUNI předměty mají vlastní složky `20 Courses/<KÓD>/` i `70 Attachments/<KÓD>/`; materiály se tahají z IS MU přes `.tools/muni-scrape.mjs`.

## Uzavřené

| Semestr | Kr. | Poznámka |
|---|---|---|
| [[S1 - ZS 2025-26]] | 30 | 7 předmětů, vše splněno |
| [[S2 - LS 2025-26]] | 30 | 6 předmětů, vše splněno |

## Plánované

| Semestr | Kr. | Poznámka |
|---|---|---|
| [[S4 - LS 2026-27]] | 27 | 5 zkoušek |
| [[S5 - ZS 2027-28]] | 12 | bakalářský seminář |
| [[S6 - LS 2027-28]] | 25 | praxe + projekt + SBZ |

## Kredity

- Povinné předměty v plánu: **154 kr.**
- Povinně volitelné: **min. 13 kr.**
- Součet: 167 → do 180 zbývá **13 kr.**

To poslední číslo v plánu nikde není. Než začneš řešit volitelné, zjisti v UIS, čím se doplňuje — TV, další jazyk, nebo volný předmět. Rozhoduje se to dřív, než by člověk čekal.

## Pozor na dvě skupiny

V UIS máš předměty ve dvou skupinách programu: **B-EM** a **EBBM**. V ZS 2026/27 to znamená 4 předměty z jedné a 2 z druhé (DS, FU). Než začneš počítat, co ti chybí, ověř si, jak se ty dvě skupiny sčítají do jednoho studijního plánu — na první pohled to není zřejmé.

## Přidání předmětu

1. Složka `20 Courses/<KÓD>/`
2. Šablona [[Course MOC]] → `<KÓD>.md`
3. Odkaz z [[Home]] a z odpovídajícího semestru v `10 Semesters`.
4. Sylabus z IS do `70 Attachments`, odkaz z noty.
