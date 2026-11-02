---
type: lecture
status: active
course: EBC-ST
lang: cs
created: 2026-11-01
updated: 2026-11-01
tags: [lecture]
---

# Spojitá náhodná veličina

**Na testu 3 b.** Typické zadání: „určete konstantu k, aby funkce mohla být hustotou“ — a pak distribuční funkce, pravděpodobnost intervalu a střední hodnota. Pořád dokola to samé.

## 1. Hustota není pravděpodobnost

`f(x)` je **hustota**, ne pravděpodobnost. Pravděpodobnost je **plocha pod křivkou** nad intervalem. Z toho plynou dvě věci, které lidi pletou:

- Hustota může být větší než 1 (klidně 3 nebo 50). Pravděpodobnost ne, ta je vždy 0–1.
- `P(X = 1,5) = 0` — plocha nad jediným bodem je nulová. Proto se vždycky ptáme na interval.

Podmínky, které musí hustota splnit:

1. `f(x) ≥ 0` všude.
2. Celková plocha `∫₋∞^∞ f(x) dx = 1`.

## 2. Postup, který funguje vždycky

1. **k** z podmínky `∫ f = 1`.
2. **F(x)** = `∫₋∞ˣ f(t) dt`, po částech (před intervalem 0, za intervalem 1).
3. **P(a < X < b)** = `F(b) − F(a)`.
4. **E(X)** = `∫ x·f(x) dx`.
5. **D(X)** = `E(X²) − [E(X)]²`, kde `E(X²) = ∫ x²·f(x) dx`.

## 3. Vzorový příklad celý

`f(x) = k·x` pro `x ∈ (0; 2)`, jinak 0.

**k:** `∫₀² k·x dx = k·[x²/2]₀² = 2k = 1` → `k = 1/2`. Tedy `f(x) = x/2`.

**F(x):**
- `x ≤ 0`: `F(x) = 0`
- `0 < x < 2`: `F(x) = ∫₀ˣ t/2 dt = x²/4`
- `x ≥ 2`: `F(x) = 1`

**P(0,5 < X < 1,5):** `F(1,5) − F(0,5) = 2,25/4 − 0,25/4 = 0,5`

**E(X):** `∫₀² x·(x/2) dx = [x³/6]₀² = 8/6 = 4/3 ≈ 1,333`

Interpretace E(X): je to **těžiště plochy** pod hustotou. Kdybys plochu vystřihl z papíru, převáží se v 1,333. Není to střed intervalu (1), protože plocha je víc nakupená vpravo.

**D(X):** `E(X²) = ∫₀² x²·(x/2) dx = [x⁴/8]₀² = 2`, takže `D(X) = 2 − 16/9 = 2/9 ≈ 0,222`.

## 4. Dva tvary, které se opakují

| Rozdělení | Hustota | F(x) | E(X) |
|---|---|---|---|
| Rovnoměrné na (a; b) | `1/(b − a)` | `(x − a)/(b − a)` | `(a + b)/2` |
| Exponenciální (λ) | `λ·e^(−λx)`, x > 0 | `1 − e^(−λx)` | `1/λ` |

U rovnoměrného je hustota konstanta — celá plocha je obdélník, proto se k dopočítá hlavou.

## 5. Časté chyby

- Záměna hustoty a pravděpodobnosti („f(1) = 0,5, takže to je 50 %“ — není).
- Špatná mocnina při integraci: `∫x² dx = x³/3`, ne `x³/2`.
- Zapomenutá krajní pásma F: `x ≤ 0` a `x ≥ 2` tam musí být, i když je zadání „jen“ na intervalu.
- E(X) spočítané jako střed intervalu.
- Pravděpodobnost intervalu spočítaná jako `f(b) − f(a)` místo `F(b) − F(a)`.

## 6. Zkus si sám

`f(x) = k·(2 − x)` pro `x ∈ (0; 2)`, jinak 0.

- **a)** Urči k.
- **b)** Urči F(x) na (0; 2).
- **c)** Vypočítej P(X > 1).
- **d)** Vypočítej E(X).

<details>
<summary>Řešení (klikni, až to budeš mít)</summary>

**a)** `∫₀² k(2−x) dx = k·[2x − x²/2]₀² = k·(4 − 2) = 2k = 1` → `k = 1/2`

**b)** `F(x) = ∫₀ˣ (1/2)(2−t) dt = (1/2)[2t − t²/2]₀ˣ = x − x²/4`

**c)** `P(X > 1) = 1 − F(1) = 1 − (1 − 0,25) = 0,25`

**d)** `E(X) = (1/2)∫₀² x(2−x) dx = (1/2)[x² − x³/3]₀² = (1/2)(4 − 8/3) = 2/3 ≈ 0,667`

</details>

---

Matematika k tomu: [[Z01 - Lekce - Integrace a derivace]] · Zpět: [[Z01 - Zápočtový test]]
