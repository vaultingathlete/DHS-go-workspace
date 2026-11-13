---
type: exam
status: active
course: EBC-ST
lang: cs
created: 2026-11-13
updated: 2026-11-13
tags: [exam]
---

# Z01 — Rozhodovací strom a vzorcový list (EBC-ST)

Z [[ST - P03 - Bodové odhady.pdf]], [[ST - P08 - Testování statistických hypotéz.pdf]], [[ST - P10 - Testování hypotéz (10.-12. týden).pdf]] a [[ST - C09 - Test dobré shody.pdf]]. Vzorce jsou přepsané z přednášek; oficiální vzorcový list je jediný povolený papír — tenhle list je na učení, ne do testu.

**Dvě části:** **A. Odhady** — to je na 18. 11. **B. Testy hypotéz** — podle oficiálního rozpisu na 18. 11. nejsou; je to blok ke zkoušce. Kdyby se na testu objevily, je to nad rozpis.

---

## A. Odhady — na 18. 11.

### A.1 Bodové odhady

- `x̄ = (1/n) Σ x_i`
- `s²_{n−1} = 1/(n−1) Σ (x_i − x̄)²`, `s_{n−1} = √s²`
- `p = m/n` (relativní četnost)
- `r` = Pearsonův korelační koeficient

### A.2 Interval pro střední hodnotu μ

| Situace | Interval | Kvantil |
|---|---|---|
| σ známé | `x̄ ± u_{1−α/2} · σ/√n` | u |
| σ neznámé, malé n | `x̄ ± t_{1−α/2}(n−1) · s_{n−1}/√n` | t(n−1) |
| σ neznámé, velké n | `x̄ ± u_{1−α/2} · s_{n−1}/√n` | u (přibližně) |

Jednostranné:

- horní mez: `μ ≤ x̄ + t_{1−α}(n−1) · s/√n`
- dolní mez: `μ ≥ x̄ − t_{1−α}(n−1) · s/√n`
- pro známé σ nahraď `t` za `u` a `s` za `σ`.

`SE = s/√n` je směrodatná chyba.

### A.3 Interval pro rozptyl σ²

```
((n−1)·s²) / χ²_{1−α/2}(n−1)  ≤  σ²  ≤  ((n−1)·s²) / χ²_{α/2}(n−1)
```

- Pro σ odmocni obě meze.
- Jednostranná dolní mez: `σ² ≥ (n−1)s² / χ²_{1−α}(n−1)`.
- Jednostranná horní mez: `σ² ≤ (n−1)s² / χ²_{α}(n−1)`.
- Předpoklad: normalita.

### A.4 Interval pro relativní četnost π

```
p ± u_{1−α/2} · √( p(1−p) / n )
```

- Podmínka: `n·π·(1−π) > 9`; v praxi dosaď `p`.
- Jednostranné meze stejně jako u μ, jen s `u`.

### A.5 Interval pro korelační koeficient ρ

1. `Z = ½ · ln((1+r)/(1−r))`
2. `ζ ∈ Z ± u_{1−α/2} / √(n−3)`
3. Zpět: `ρ = (e^{2ζ} − 1) / (e^{2ζ} + 1)`

Předpoklad: dvourozměrná normalita.

### A.6 Přípustná chyba a velikost výběru

| Co | Vzorec | Poznámka |
|---|---|---|
| Δ pro μ | `Δ = u_{1−α/2} · σ/√n` | σ známé; jinak dosaď s |
| n pro μ | `n ≥ (u²_{1−α/2} · σ²) / Δ²` | zaokrouhli nahoru |
| Δ pro π | `Δ = u_{1−α/2} · √(p(1−p)/n)` | p z předvýběru |
| n pro π | `n ≥ (u²_{1−α/2} · p(1−p)) / Δ²` | zaokrouhli nahoru |

### A.7 Který interval použít

| Odhaduji | Použij | Kvantil |
|---|---|---|
| průměr, σ známé | `x̄ ± u·σ/√n` | u |
| průměr, σ neznámé | `x̄ ± t·s/√n` | t(n−1) |
| rozptyl | `(n−1)s²/χ²` | χ²(n−1) |
| podíl | `p ± u·√(p(1−p)/n)` | u |
| korelaci | Fisher Z | u |

### A.8 Časté chyby

- `σ` vs. `s`: σ je známé z populace, s je z výběru.
- `n` vs. `n−1`: rozptyl děl `n−1`; df pro t je `n−1`.
- `u` vs. `t`: malé n a neznámé σ → t.
- Interval je o **parametru**, ne o jednotlivých datech. „95 %“ = kdybych výběr opakoval, 95 % intervalů by parametr obsahovalo.
- `n` vždy nahoru.
- Jednotky a zaokrouhlení: piš je do závěru.

---

## B. Testy hypotéz — blok ke zkoušce

### B.1 Rámec

1. `H0` (nulová) vs. `H1` (alternativní). `H1` určuje jednostranný/oboustranný test.
2. Hladina významnosti `α` (0,05 / 0,01 / 0,10).
3. Testové kritérium `T` a jeho rozdělení za `H0`.
4. Kritický obor `Wα`: hodnoty, které svědčí proti `H0`.
5. Závěr: `T ∈ Wα` → **zamítáme H0**; jinak **nezamítáme** (to není „přijímáme“).

| | H0 pravdivá | H0 nepravdivá |
|---|---|---|
| zamítáme H0 | chyba 1. druhu (α) | správně |
| nezamítáme H0 | správně | chyba 2. druhu (β) |

`p`-hodnota = pravděpodobnost, že za platnosti H0 nabude testová statistika své hodnoty nebo hodnot ještě extrémnějších. `p < α` → zamítáme H0.

| H1 | Kritický obor | p-hodnota |
|---|---|---|
| `μ ≠ μ0` | oba konce | 2 × min |
| `μ > μ0` | pravý konec | `P(T ≥ t)` |
| `μ < μ0` | levý konec | `P(T ≤ t)` |

### B.2 Rozhodovací strom

| Otázka | Test | Kritérium | Rozdělení / df |
|---|---|---|---|
| Je výběr normální? | Shapiro-Wilk (malé n), KS/Lilliefors, Jarque-Bera, D'Agostino | W, D, JB | software |
| Pochází z daného rozdělení? | χ² dobré shody | `Σ(f−np)²/np` | χ²(r−s−1) |
| Jsou dva znaky nezávislé? | χ² v kontingenční tabulce | `ΣΣ(f−np)²/np` | χ²((r−1)(s−1)) |
| μ = μ0? | jednovýběrový t (σ neznámé) / U (σ známé) | `(x̄−μ0)/(s/√n)` | t(n−1) / N(0,1) |
| σ² = σ0²? | χ² test rozptylu | `(n−1)s²/σ0²` | χ²(n−1) |
| π = π0? | test relativní četnosti | `(p−π0)/√(π0(1−π0)/n)` | N(0,1) |
| ρ = 0? | t test korelace | `r√((n−2)/(1−r²))` | t(n−2) |
| ρ = c? | Fisher Z | `(Z−Zc)√(n−3)` | N(0,1) |
| μ1 = μ2 (nezávislé)? | dvouvýběrový t / U | viz B.7 | t / N(0,1) |
| μd = 0 (párové)? | párový t | `d̄/√(s_d²/n)` | t(n−1) |
| σ1² = σ2²? | F test | `s1²/s2²` | F(n1−1, n2−1) |
| π1 = π2? | dvě relativní četnosti | `(p1−p2)/√(...)` | N(0,1) |
| ρ1 = ρ2? | Fisher Z | `(Z1−Z2)/√(1/(n1−3)+1/(n2−3))` | N(0,1) |
| μ1 = … = μk? | ANOVA | `(sk²/(k−1))/(sr²/(N−k))` | F(k−1, N−k) |
| medián = c / párové, non-normal | znaménkový, Wilcoxon | viz B.9 | N(0,1) pro velké n |
| dva nezávislé, non-normal | Mann-Whitney | Gretl | — |

### B.3 Testy rozdělení (normalita)

- **Shapiro-Wilk:** H0 = normalita; vhodný i pro malé n; W z výstupu; `p < α` → normalitu zamítáme.
- **Kolmogorov-Smirnov:** `D = max_i |F(x_i) − Φ(x_i)|`; dvouvýběrová verze `D = (1/n) max_i |F1(x_i) − F2(x_i)|`; Lillieforsova varianta = neznámé parametry.
- **Jarque-Bera:** `JB = (n/6)·(k3² + k4²/4)`; asymptoticky χ²; k3 = šikmost, k4 = špičatost.
- **D'Agostino:** založený na šikmosti a špičatosti; p z software.
- **Pozor:** test normality testuje H0 = normalita. Zamítnutí → data nejsou normální → neparametrické testy.

### B.4 Test dobré shody

```
χ² = Σ_{i=1}^{r} (f_i − n·p_i)² / (n·p_i)
Wα = [ χ²_{1−α}(ν), ∞ )
ν = r − s − 1
```

- `f_i` = pozorovaná četnost, `n·p_i` = očekávaná (teoretická) četnost.
- `r` = počet tříd **po sloučení**, `s` = počet odhadnutých parametrů.
- Podmínka: každá očekávaná četnost **> 5**; jinak slučuj sousední třídy (a sniž `r`).
- `s`: 0 = rozdělení plně určeno; 1 = odhaduješ jeden parametr (Poisson λ, binomické p, exponenciální λ); 2 = normální μ i σ².
- Zamítáme H0 → data nepocházejí z daného rozdělení.

### B.5 Kontingenční tabulka

```
χ² = Σ_i Σ_j (f_ij − n·p_ij)² / (n·p_ij)
n·p_ij = (řádkový součet · sloupcový součet) / n
ν = (r − 1)(s − 1)
```

- H0: znaky jsou nezávislé; H1: existuje závislost.
- Zamítáme H0 → mezi znaky je závislost.
- Očekávané četnosti > 5.

### B.6 Jednovýběrové testy

| Test | Kritérium | Rozdělení | Poznámka |
|---|---|---|---|
| střední hodnota, σ známé | `U = (x̄−μ0)/(σ/√n)` | N(0,1) | normalita |
| střední hodnota, σ neznámé | `t = (x̄−μ0)/(s/√n)` | t(n−1) | normalita |
| rozptyl | `χ² = (n−1)s²/σ0²` | χ²(n−1) | oboustranný kritický obor |
| relativní četnost | `U = (p−π0)/√(π0(1−π0)/n)` | N(0,1) | `nπ0(1−π0)>9` |
| korelace, ρ=0 | `t = r√((n−2)/(1−r²))` | t(n−2) | normalita |
| korelace, ρ=c | `U = (Z−Zc)√(n−3)` | N(0,1) | `Z=½ln((1+r)/(1−r))` |

### B.7 Dvouvýběrové testy

- **Střední hodnoty, známé rozptyly:** `U = (x̄1−x̄2)/√(σ1²/n1 + σ2²/n2) ~ N(0,1)`.
- **Neznámé, homogenní:** `t = (x̄1−x̄2)/√(s_p²(1/n1+1/n2)) ~ t(n1+n2−2)`, `s_p² = ((n1−1)s1²+(n2−1)s2²)/(n1+n2−2)`.
- **Neznámé, nehomogenní (Welch):** `t = (x̄1−x̄2)/√(s1²/n1+s2²/n2) ~ t(ν)`, `ν = (s1²/n1+s2²/n2)² / [ (s1²/n1)²/(n1−1) + (s2²/n2)²/(n2−1) ]`.
- **Párové:** `t = d̄/√(s_d²/n) ~ t(n−1)`, `d_i = x_i − y_i`.
- **Rozptyly:** `F = s1²/s2² ~ F(n1−1, n2−1)`, oboustranný.
- **Relativní četnosti:** `U = (p1−p2)/√(p1(1−p1)/n1 + p2(1−p2)/n2) ~ N(0,1)`, `n_iπ_i(1−π_i)>9`.
- **Korelace:** `U = (Z1−Z2)/√(1/(n1−3)+1/(n2−3)) ~ N(0,1)`.

### B.8 ANOVA

```
s_r² = Σ_i Σ_j (x_ij − x̄_i)²        (uvnitř skupin)
s_k² = Σ_i n_i (x̄_i − x̄)²           (mezi skupinami)
F = (s_k²/(k−1)) / (s_r²/(N−k))  ~ F(k−1, N−k)
```

- H0: `μ1 = μ2 = … = μk`; H1: alespoň jedna se liší.
- Předpoklady: normalita, homogenita rozptylů, nezávislost.
- Po zamítnutí H0 → post-hoc (Tukey): `q = |x̄_i−x̄_j| / √( (s_r²/(N−k)) · ½(1/n_i+1/n_j) )`; srovnej s `q_{1−α}(k, N−k)`.

### B.9 Neparametrické testy

- **Znaménkový test:** `U = (2m−n)/√n ~ N(0,1)`; `m` = počet kladných rozdílů, `n` = počet nenulových rozdílů; `m+ ~ Bi(n, 0,5)`; pro n > 20 asymptoticky.
- **Wilcoxon (jednovýběrový/párový):** `T+` = součet pořadí kladných rozdílů, `T−` = součet pořadí záporných; `E(T+) = n(n+1)/4`, `D(T+) = n(n+1)(2n+1)/24`; `U = (T+−E(T+))/√D(T+) ~ N(0,1)` pro n > 30; `T+ + T− = n(n+1)/2`.
- **Mann-Whitney (dvouvýběrový):** spojený výběr, pořadí, součty `T_i`; pro n > 30 asymptoticky; H0: shodné rozdělení/mediány; použij Gretl.
- **Kruskal-Wallis:** neparametrická ANOVA pro 3+ skupiny; v P10 není, je v sylabu — pro zkoušku se ho nauč zvlášť.

### B.10 C09 — mapa příkladů

**Hlavní příklady (bez výsledků v PDF):**

| # | Test | Co dopočítat | df |
|---|---|---|---|
| 1 | Poisson (5 %) | λ z průměru; sloučit třídy s E < 5 | r−1−1 |
| 2 | rovnoměrné na 150–200 (10 %) | nic, meze dané | r−0−1 |
| 3 | normální μ=175, σ²=625 (1 %) | nic, parametry dané | r−0−1 |
| 4 | binomické, 3 kostky (1 %) | p = 1/3 ze symetrické kostky; když se odhaduje, s=1 | r−s−1 |
| 5 | nezávislost pohlaví × spokojenost (1 %) | očekávané četnosti z marginálů | (2−1)(3−1)=2 |

**Procvičovací příklady s výsledky (z C09):**

| # | Test | r po sloučení | s | df | χ² | Kvantil χ²_{1−α}(ν) | Závěr |
|---|---:|---:|---:|---:|---|---|---|
| 1 | exponenciální (1 %) | 5 | 1 | 3 | 25,79 | 11,34 | zamítáme |
| 2 | Poisson (5 %) | 5 | 1 | 3 | 8,09 | 7,81 | zamítáme |
| 3 | normální μ=1000, σ=50 (5 %) | 3 | 0 | 2 | 2,66 | 5,99 | nezamítáme |
| 4 | binomické (5 %) | 4 | 1 | 2 | 3,64 | 5,99 | nezamítáme |
| 5 | rovnoměrné (1 %) | 5 | 0 | 4 | 11,91 | 13,28 | nezamítáme |
| 6 | hypergeometrické (5 %) | 3 | 0 | 2 | 6,00 | 5,99 | zamítáme |

**Postup u dobré shody:**

1. Napiš H0 (rozdělení) a H1.
2. Zjisti, zda jsou parametry dané, nebo je odhaduješ (`s`).
3. Spočítej `p_i` pro každou třídu (u spojitých z distribuční funkce).
4. Vypočti `E_i = n·p_i`; pokud je některé ≤ 5, sluč sousední třídy.
5. Spočítej `χ²` a `ν = r − s − 1`.
6. Najdi `χ²_{1−α}(ν)`; `χ² > kvantil` → zamítáme H0.

### B.11 Gretl

- Kvantily: **Nástroje → Statistické tabulky**; rozdělení + df.
- p-hodnota: z výstupu testu; pro ruční výpočet použij kalkulačku.
- Oboustranně: u₀,₉₅ = 1,645 (90 %) · u₀,₉₇₅ = 1,96 (95 %) · u₀,₉₉₅ = 2,576 (99 %).
- Jednostranně: u₀,₉ = 1,282 · u₀,₉₅ = 1,645 · u₀,₉₉ = 2,326.
- χ² z přednášek: χ²₀,₉₅(3)=7,81 · χ²₀,₉₉(3)=11,34 · χ²₀,₉₅(2)=5,99 · χ²₀,₉₉(4)=13,28 · χ²₀,₉₉(1)=6,63.
- Ověř si, že umíš najít t a χ² kvantil, ne jen normální.

### B.12 Pasti

1. **Nezamítnutí H0 ≠ přijetí H0.**
2. **p-hodnota není P(H0).** Je to pravděpodobnost dat za H0.
3. **Jednostranný vs. oboustranný:** rozhoduje H1; u oboustranného zdvoj p-hodnotu a dej kritický obor na oba konce.
4. **χ² testy jsou vždy pravostranné.**
5. **df:** dobrá shoda `r−s−1`; kontingence `(r−1)(s−1)`; t `n−1`; dvouvýběrové `n1+n2−2`; F `(n1−1, n2−1)`; ANOVA `(k−1, N−k)`.
6. **Očekávané četnosti > 5.** Sloučení snižuje `r` a mění df.
7. **Normální rozdělení:** pokud odhaduješ μ i σ², `s=2`.
8. **Pooled vs. Welch:** nejdřív F-test homogenity; když zamítne, použij Welch.
9. **Párové vs. nezávislé:** stejné objekty dvakrát → párové.
10. **Fisher Z:** interval se počítá na Z a zpět transformuje; test ρ=c také na Z.
11. **Rozptyl:** oboustranný kritický obor, ne jen horní konec.
12. **Jednotky a kontext:** závěr napiš větou, ne jen „zamítáme“.

---

Zpět: [[EBC-ST]] · Plán: [[Z01 - Zápočtový test]] · Semestr: [[S3 - ZS 2026-27]]
