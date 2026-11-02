---
type: exam
status: active
course: EBC-ST
date: 2026-11-01
lang: cs
created: 2026-10-31
updated: 2026-10-31
tags: [exam, diagnostic]
---

# Z01 — Diagnostika (EBC-ST)

**Zadání:** 8 příkladů, 30 bodů, 40 minut. Složení je stejné jako u zápočtového testu — jen v menším.
**Povoleno:** kalkulačka, [[ST - Vzorce.pdf | vzorcový list]], Gretl.
**Nepovoleno:** sbírky, poznámky, vlastní tahák. Jinak z toho nevyjde nic užitečného.

Pravidlo: příklad, na kterém sedíš víc než 5 minut, přeskoč a označ si ho. Bodování po příkladech. Řešení je na konci — nečti ho dřív.

---

## 1. Popisná statistika (5 b)

Vedoucí provozovny zapsal hodinové mzdy osmi brigádníků (Kč/h):

`120 · 135 · 128 · 142 · 155 · 130 · 148 · 125`

- **a)** (2 b) Vypočtěte průměr a medián.
- **b)** (3 b) Vypočtěte rozptyl, směrodatnou odchylku, variační koeficient a koeficient šikmosti — podle vzorců ze vzorcového listu (dělení `n`).

## 2. Podmíněná pravděpodobnost (3 b)

Firma odebírá díly ze dvou linek. Linka **A** dodává 60 % dílů a 2 % z nich jsou zmetky. Linka **B** dodává 40 % dílů a 5 % jsou zmetky.

- **a)** Jaká je pravděpodobnost, že náhodně vybraný díl je zmetek?
- **b)** Vybraný díl je zmetek. Jaká je pravděpodobnost, že pochází z linky A?

## 3. Diskrétní náhodná veličina (3 b)

Hráč hází třikrát na koš, každý hod nezávisle, pravděpodobnost koše je 0,7. Náhodná veličina X je počet košů.

- **a)** P(X = 2)
- **b)** P(X ≥ 1)
- **c)** E(X) a D(X)

## 4. Spojitá náhodná veličina (3 b)

Náhodná veličina X má hustotu

`f(x) = k·x²` pro `x ∈ (1; 2)`, jinak `f(x) = 0`.

- **a)** Určete konstantu k.
- **b)** Určete distribuční funkci F(x).
- **c)** Vypočtěte P(X > 1,5).
- **d)** Vypočtěte E(X).

## 5. Normální rozdělení (4 b)

Hmotnost vykrmovaného kuřete má rozdělení N(2100 g; 250² g²).

- **a)** P(X < 1900)
- **b)** P(1950 < X < 2250)
- **c)** 90. percentil hmotnosti

## 6. Normální rozdělení (5 b)

Stejné rozdělení jako v příkladu 5.

- **a)** Pod jakou hmotnost se dostane nejlehčích 10 % kuřat?
- **b)** Jaká je pravděpodobnost, že se náhodně vybrané kuře od průměru liší o víc než 300 g?
- **c)** Jaký podíl kuřat leží v rozmezí 1850–2350 g?

## 7. Intervalový odhad (4 b)

Při kontrole 25 balení byla zjištěna průměrná hmotnost 68,4 kg a směrodatná odchylka 8,2 kg. Sestrojte 95% interval spolehlivosti pro střední hodnotu a **vysvětlete ho větou**.

## 8. Přípustná chyba (3 b)

- **a)** (2 b) Směrodatná odchylka hmotnosti je 8,2 kg. Kolik balení musíme zvážit, aby 95% interval měl přípustnou chybu nejvýš 2 kg?
- **b)** (1 b) Podíl vadných výrobků odhadujeme na 0,3. Kolik kusů potřebujeme, aby 95% interval pro podíl měl přípustnou chybu nejvýš 0,03?

---

## Řešení

Tady přestat číst, dokud to nemáš spočítané.

### 1. Popisná statistika

n = 8, součet = 1083.

- **a)** Průměr `x̄ = 1083 / 8 = 135,375 ≈ 135,4 Kč/h`.
  Seřazený soubor: 120, 125, 128, 130, **135, 142**, 148, 155. Medián je průměr 4. a 5. hodnoty: `(130 + 135) / 2 = 132,5 Kč/h`.
- **b)** Součet čtverců odchylek = 1015,875.
  `s² = 1015,875 / 8 = 126,98` → `s = 11,27 Kč/h`.
  `Vx = 11,27 / 135,375 = 0,083` → variabilita 8,3 %, nízká.
  `k3 = 0,398` → mírně pozitivní šikmost, mzdy mají delší pravý ocas (pár vyšších mezd).

*Pozn.: s dělením (n−1) by vyšlo s² = 145,13 a s = 12,05. U popisné statistiky se drž vzorcového listu — počítáš celý soubor, ne odhad.*

### 2. Podmíněná pravděpodobnost

- **a)** Úplná pravděpodobnost: `P(Z) = 0,6·0,02 + 0,4·0,05 = 0,012 + 0,020 = 0,032` — 3,2 % dílů jsou zmetky.
- **b)** Bayes: `P(A|Z) = 0,012 / 0,032 = 0,375`. Zmetek pochází z linky A s pravděpodobností 37,5 %, i když linka A dodává 60 % dílů — protože kazí méně.

### 3. Diskrétní náhodná veličina

Binomické rozdělení, n = 3, p = 0,7.

- **a)** `P(X=2) = C(3,2)·0,7²·0,3¹ = 3·0,49·0,3 = 0,441`
- **b)** `P(X≥1) = 1 − P(X=0) = 1 − 0,3³ = 1 − 0,027 = 0,973`
- **c)** `E(X) = n·p = 2,1` · `D(X) = n·p·(1−p) = 3·0,7·0,3 = 0,63`, tedy `σ = 0,794`

### 4. Spojitá náhodná veličina

- **a)** `∫₁² k·x² dx = k·[x³/3]₁² = k·(8/3 − 1/3) = k·7/3 = 1` → `k = 3/7 ≈ 0,4286`
- **b)** Pro `x ∈ (1; 2)`: `F(x) = ∫₁ˣ (3/7)t² dt = (x³ − 1)/7`. Mimo: `F(x) = 0` pro x ≤ 1, `F(x) = 1` pro x ≥ 2.
- **c)** `P(X > 1,5) = 1 − F(1,5) = 1 − (3,375 − 1)/7 = 1 − 0,3393 = 0,6607`
- **d)** `E(X) = ∫₁² x·(3/7)x² dx = (3/7)·[x⁴/4]₁² = (3/7)·(15/4) = 45/28 ≈ 1,607`

### 5. Normální rozdělení

μ = 2100, σ = 250, `Z = (X − 2100)/250`.

- **a)** `P(X < 1900) = Φ((1900−2100)/250) = Φ(−0,8) = 0,2119` → 21,2 % kuřat je lehčích než 1,9 kg.
- **b)** `P(1950 < X < 2250) = Φ(0,6) − Φ(−0,6) = 0,7257 − 0,2743 = 0,4514` → 45,1 %.
- **c)** `x₀,₉ = 2100 + 1,2816·250 = 2420,4 g` → 90 % kuřat váží do 2,42 kg.

### 6. Normální rozdělení

- **a)** `x₀,₁ = 2100 − 1,2816·250 = 1779,6 g` → nejlehčích 10 % má do 1,78 kg.
- **b)** `P(|X−2100| > 300) = 2·(1 − Φ(1,2)) = 2·0,1151 = 0,2301` → 23 %.
- **c)** `±(2350−2100)/250 = ±1σ` → `2·Φ(1) − 1 = 0,6827`, tedy 68,3 %. Tohle je ta pravidlová věc, kterou je dobré mít v hlavě: ±1σ ≈ 68 %, ±2σ ≈ 95 %, ±3σ ≈ 99,7 %.

### 7. Intervalový odhad

σ neznámé → t-rozdělení, `ν = n − 1 = 24`, `t₀,₉₇₅(24) = 2,0639`.

`68,4 ± 2,0639·(8,2/√25) = 68,4 ± 2,0639·1,64 = 68,4 ± 3,38`

**Interval: (65,02; 71,78) kg.** Věta: „S 95% spolehlivostí leží skutečná průměrná hmotnost balení mezi 65,0 a 71,8 kg.“

*Kdo použil u = 1,96 místo t, dostal (65,2; 71,6) — číslo blízko, ale postup špatně. Za to se body ztrácejí.*

### 8. Přípustná chyba

- **a)** `n = (u·σ/Δ)² = (1,96·8,2/2)² = 8,036² = 64,58` → **65 balení** (nahoru, nikdy dolů).
- **b)** `n = (u²·p·(1−p))/Δ² = (1,96²·0,3·0,7)/0,03² = 0,8067/0,0009 = 896,4` → **897 kusů**.

---

## Jak číst výsledek

| Body | Co to znamená | Co dělat |
|---|---|---|
| 24–30 | Základ máš. Chybí jen rutina a rychlost. | Simulace 1 a 2, hlavně čas. Novou látku neřeš. |
| 15–23 | Na zápočet to je, ale 16 bodů z normálu a odhadů je vratkých. | Drž plán, od 7. 11. hlavně normální rozdělení a odhady. |
| 8–14 | Díry v bloku 1–3 se táhnou do odhadů. | Reading week věnuj blokům 1–3, odhady od 9. 11. denně. |
| 0–7 | Na hodinu denně je to málo. | Řekni si o intenzivnější režim nebo o doučování — 30 b z testu a 60 b z e-testu je velký balík. |

**Nejdůležitější:** co ti nevyšlo, napiš jedním řádkem do „Co neumím“ v [[Z01 - Zápočtový test]]. „Nevím normální rozdělení“ je k ničemu; „nevím, kdy použít t místo u“ je zadání na jedno odpoledne.

---

Zpět: [[Z01 - Zápočtový test]] · [[EBC-ST]]
