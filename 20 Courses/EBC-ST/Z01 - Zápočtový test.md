---
type: exam
status: active
course: EBC-ST
date: 2026-11-16
lang: cs
created: 2026-10-31
updated: 2026-10-31
tags: [exam]
---

# Z01 — Zápočtový test (EBC-ST)

**Forma:** písemný test ve studovně — 30 b, minimum 15 b (50 %)
**Termín:** 9. týden, 16.–22. 11. 2026 (řádný) · opravné 11.–13. týden, 2 pokusy; ve zkouškovém už opravit nelze
**Přihlášení:** UIS, předem — platí i pro opravné termíny
**Pomůcky:** kalkulačka, oficiální vzorcový list (nepozměněný), Gretl · vlastní papíry, telefony, chytré hodinky ne

## Rozpis bodů

| # | Část | Body | Umím? |
|---|---|---|---|
| 1 | Popisná statistika — dva příklady | 5 | ⬜ |
| 2 | Podmíněná pravděpodobnost | 3 | ⬜ |
| 3 | Diskrétní náhodná veličina | 3 | ⬜ |
| 4 | Spojitá náhodná veličina | 3 | ⬜ |
| 5 | Normální rozdělení | 4 | ⬜ |
| 6 | Normální rozdělení | 5 | ⬜ |
| 7 | Intervalový odhad | 4 | ⬜ |
| 8 | Intervalový odhad — přípustná chyba | 3 | ⬜ |

`⬜` neumím · `🟨` matně · `✅` umím vysvětlit bez poznámek

## Co z toho plyne

- **16 z 30 bodů je normální rozdělení + intervalové odhady.** To je zároveň nejnovější látka (týdny 6–8). Kdo tohle umí, má zápočet; kdo ne, dohání to na opravných termínech v prosinci.
- **Testování hypotéz na zápočtovém testu není.** Ani jednou — žádný t-test, ANOVA, Kruskal-Wallis, testy dobré shody. To je až e-test a ústní u zkoušky. Do 22. 11. na to nešahat.
- **Popisná statistika je největší samostatný blok (5 b) a nejrychlejší na jistotu.** Dva příklady, vzorce máš na papíře, jde jen o přesnost.

## Plán do testu

Od soboty 31. 10. do testu 16 dní. Tempo je jedna hodina denně, o víkendu víc; kdo má den jen 20 minut, jede verzi „minimum“ níže.

### Týden 7 — reading week (2.–8. 11.)

| Datum | Co | Detail | min |
|---|---|---|---|
| Ne 1. 11. | Diagnostika | [[Z01 - Diagnostika]] na 40 min, pak rozbor. Zjistíš, kde začít. | 60 |
| Po 2. 11. | Popisná statistika I | Úroveň: průměr, medián, modus, kvantily, geometrický a harmonický průměr. [[ST - P01 - Statistické zkoumání, popisná statistika.pdf]] | 60 |
| Út 3. 11. | Popisná statistika II | Variabilita a tvar: rozptyl, směrodatná odchylka, variační koeficient, šikmost, špičatost. Grupovaná data. [[ST - P02 - Popisná statistika II.pdf]] + [[ST - Sbírka - Popisná statistika.pdf]] | 60 |
| St 4. 11. | Pravděpodobnost | Klasická (kombinatorika) a podmíněná (Bayes, úplná pravděpodobnost). [[ST - P03 - Pravděpodobnost.pdf]] + [[ST - Sbírka - Pravděpodobnost.pdf]] | 60 |
| Čt 5. 11. | Diskrétní NV | Binomické, Poissonovo, hypergeometrické; E(X), D(X). [[ST - P04 - Diskrétní náhodná veličina.pdf]] + [[ST - Sbírka - Náhodné veličiny.pdf]] | 60 |
| Pá 6. 11. | Spojitá NV | Hustota, distribuční funkce, rovnoměrné a exponenciální rozdělení. [[ST - P05-06 - Spojitá NV, normální rozdělení.pdf]] | 60 |
| So 7. 11. | Normální rozdělení I | Standardizace, tabulka Φ, výpočet pravděpodobnosti. [[ST - C06 - Normální rozdělení.pdf]] | 90 |
| Ne 8. 11. | Normální rozdělení II | Opačný směr: kvantily, „kolik procent leží mezi…“. Gretl. Pak test nanečisto jen z bloků 1–3. | 90 |

### Týden 8 (9.–15. 11.)

| Datum | Co | Detail | min |
|---|---|---|---|
| Po 9. 11. | Bodové a intervalové odhady | Interval pro μ, σ známé i neznámé (t-rozdělení). [[ST - P07 - Reading week - bodové a intervalové odhady.pdf]] | 60 |
| Út 10. 11. | Intervaly dokola | Interval pro podíl a pro rozptyl; čtení zadání — co je σ, co je s, co je n. [[ST - Sbírka - Intervalové odhady.pdf]] | 60 |
| St 11. 11. | Přípustná chyba | Výpočet n, přepočet na Δ, zaokrouhlování nahoru. | 45 |
| Čt 12. 11. | Simulace 1 | Celý test 30 b na 45 min, bez koukání do řešení. | 90 |
| Pá 13. 11. | Rozbor | Každá chyba → jeden řádek do „Co neumím“. Druhá sada příkladů na totéž. | 60 |
| So 14. 11. | Simulace 2 | Jiná zadání, čas na 40 min. Pak Gretl rutina na kvantily. | 90 |
| Ne 15. 11. | Lehké opakování | Vzorcový list, „Co neumím“, žádné nové příklady. Spát. | 30 |

**Verze minimum (20 min/den):** den 1 diagnostika, pak vždy 3 příklady z příslušné sbírky na téma dne. Normální rozdělení a odhady ale potřebují celý blok, ne 20 minut — ty dva dny si je musíš protáhnout.

## Dovednosti, které rozhodují body

1. **Interpretace celou větou.** „S 95% spolehlivostí leží průměrná hmotnost mezi 65,0 a 71,8 kg.“ Bez věty je půlka bodů pryč, i když je výpočet správně.
2. **n se zaokrouhluje nahoru**, vždy. 64,58 → 65.
3. **Pravděpodobnost kontroluj v rozsahu 0–1, rozptyl není nikdy záporný.** Hloupá chyba, kterou vidíš hned.
4. **Kvantily ber z Gretlu.** Vzorcový list dá vzorec, ne hodnotu — a tabulky se nerozdávají.
5. **Když nevíš, napiš vzorec a postup.** Částečné body existují.

## Gretl — 20 minut, které se vrátí

- Kvantil normálního rozdělení: u₀,₉₇₅ = 1,96 · u₀,₉₅ = 1,645 · u₀,₉ = 1,282.
- Kvantil t-rozdělení podle stupňů volnosti: t₀,₉₇₅(24) = 2,064.
- Ověř si, že 2,5% kvantil je záporný a stejně velký jako 97,5% — symetrie.

Přesnou cestu v menu si ověř na cvičení (Nástroje → Statistické tabulky), ať to u testu nehledáš pod tlakem.

## Lekce a vysvětlivky

- [[Z01 - Lekce - Integrace a derivace]] — minimum z matematiky: mocninné pravidlo, určitý integrál, trik „doplň plochu na 1“
- [[Z01 - Lekce - Spojitá náhodná veličina]] — hustota → F → pravděpodobnost → E(X), celý postup na dvou příkladech

## Nanečisto

- [ ] [[Z01 - Diagnostika]] — 30 b, 40 min (1. 11.)
- [ ] Simulace 1 — 12. 11.
- [ ] Simulace 2 — 14. 11.
- [ ] Den před testem: projít jen „Co neumím“

## Co neumím

<!-- Přesně tohle, ne "statistika obecně". Sem piš po každé simulaci. -->

-

## Po testu

Body: /30 · Co bylo jinak, než jsem čekal:

---

Zpět: [[EBC-ST]] · Kontext semestru: [[S3 - ZS 2026-27]]
