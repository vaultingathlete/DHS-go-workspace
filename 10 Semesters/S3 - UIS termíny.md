---
type: note
status: active
created: 2026-11-13
updated: 2026-11-13
lang: cs
semester: S3
tags: [uis, terminy]
---

# S3 — UIS termíny

Staženo přihlášenou relací z IS: **Register for examinations**, `terminy_seznam.pl?studium=150715;obdobi=829`, 2026-11-13 21:26. Čísla jsou obsazenost/kapacita **globálně**, ne moje přihláška. Zdroj: <https://is.mendelu.cz/auth/student/terminy_seznam.pl?studium=150715;obdobi=829>

## EBC-ST — zápočtový test (pre-exam credit, písemný)

| Datum | Čas | Místnost | Obsazeno | Volno |
|---|---|---|---|---|
| 18. 11. 2026 (st) | 07:15 | Studovna PEF | 20/40 | **20** |
| 18. 11. 2026 (st) | 08:20 | Studovna PEF | 54/55 | **1** |
| 18. 11. 2026 (st) | 09:25 | Studovna PEF | 40/40 | 0 |
| 18. 11. 2026 (st) | 10:30 | Studovna PEF | 60/60 | 0 |
| 18. 11. 2026 (st) | 11:35 | Studovna PEF | 30/30 | 0 |
| 19. 11. 2026 (čt) | 09:00 | Studovna PEF | 41/41 | 0 |
| 20. 11. 2026 (pá) | 09:00 | Studovna PEF | 43/43 | 0 |
| 20. 11. 2026 (pá) | 09:55 | Studovna PEF | 40/40 | 0 |
| 20. 11. 2026 (pá) | 10:55 | Studovna PEF | 50/50 | 0 |
| 4. 12. 2026 (pá) | 09:00 | Studovna PEF | 0/60 | 60 |
| 4. 12. 2026 (pá) | 10:05 | Studovna PEF | 0/20 | 20 |
| 4. 12. 2026 (pá) | 11:10 | Studovna PEF | 0/40 | 40 |
| 11. 12. 2026 (pá) | 09:00 | Studovna PEF | 0/40 | 40 |
| 11. 12. 2026 (pá) | 10:05 | Studovna PEF | 0/40 | 40 |
| 11. 12. 2026 (pá) | 11:10 | Studovna PEF | 0/40 | 40 |

**Co to znamená:** listopadový termín je **vyřešený** — moje přihláška je na **18. 11. 2026 08:20** ve Studovně PEF (potvrzeno studentem 13. 11.; IS na stránce termínů osobní přihlášku nezobrazuje, čísla výše jsou globální obsazenost). Zbývá příprava, ne hledání místa. Ostatní listopadové termíny jsou plné; prosincové (4. a 11. 12.) jsou celé volné jako oprava.

## Kolize k ověření

- **16. 12. 2026** má v IS vypsanou zkoušku EBC-ST 07:30 **a** zároveň je to datum 2. zápočtové písemky EBC-MA. Pokud by se brala zkouška ST 16. 12. dopoledne, koliduje to s MA testem — lepší volit 17. 12., 21. 12. nebo 22. 12.
- EBC-FU zápočtový e-test 8. 12. a 11. 12. — s ST se nepřekrývá.

## EBC-ST — zkouška (písemná + ústní)

| Datum | Čas | Obsazeno | Volno |
|---|---|---|---|
| 16. 12. 2026 (st) | 07:30 | 2/20 | 18 |
| 17. 12. 2026 (čt) | 07:30 | 1/40 | 39 |
| 21. 12. 2026 (po) | 07:30 | 2/40 | 38 |
| 22. 12. 2026 (út) | 07:30 | 0/40 | 40 |
| 6. 1. 2027 (st) | 07:30 | 1/40 | 39 |
| 7. 1. 2027 (čt) | 07:30 | 0/20 | 20 |
| 13. 1. 2027 (st) | 07:30 | 0/40 | 40 |
| 14. 1. 2027 (čt) | 07:30 | 0/20 | 20 |

## Ostatní předměty

- **EBC-FU** — zápočtový e-test i zkouška: první termíny 8. 12. a 11. 12. 2026, dále 16.–18. 12. a leden 2027; kapacity 70, zatím 0.
- **EBC-AZD, EBC-DS, EBC-MA, EBA-OA** — na této stránce se v nabídce neobjevily žádné termíny (buď ještě nevypsané, nebo bez termínů v tomto období).

## Poznámky

- Registrace probíhá v UIS; tato tabulka je jen přehled obsazenosti, ne přihláška.
- Automatická kontrola: skripty `is-map.mjs` + `is-terms.mjs` v workspace (relace v `.secrets/`, mimo vault).
