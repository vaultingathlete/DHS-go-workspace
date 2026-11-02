---
type: lecture
status: active
course: EBC-ST
lang: cs
created: 2026-11-01
updated: 2026-11-01
tags: [lecture, math]
---

# Integrace a derivace pro statistiku

**Proč to tu je:** ve spojité náhodné veličině a v odhadech děláš pořád dvě operace — z hustoty uděláš distribuční funkci (integrace) a zpátky (derivace). Z celé vysokoškolské matematiky na zápočtový test nepotřebuješ nic jiného.

## Derivace — tři pravidla a dost

| Funkce | Derivace |
|---|---|
| konstanta `c` | `0` |
| `xⁿ` | `n·xⁿ⁻¹` |
| `c·f(x)` | `c·f'(x)` |
| `f(x) + g(x)` | `f'(x) + g'(x)` |

Příklady: `(x³)' = 3x²` · `(x²/4)' = 2x/4 = x/2` · `(5x)' = 5` · `(2x − x²/4)' = 2 − x/2`

**K čemu:** derivace F je hustota f. Když znáš distribuční funkci a chtějí hustotu, zderivuj.

## Integrace — opačný směr

`∫xⁿ dx = xⁿ⁺¹/(n+1) + C` (pro n ≠ −1)
`∫c dx = c·x` · `∫c·f dx = c·∫f dx` · `∫(f+g) dx = ∫f + ∫g`

Příklady: `∫x dx = x²/2` · `∫x² dx = x³/3` · `∫3x² dx = x³` · `∫5 dx = 5x`

**K čemu:** z hustoty uděláš distribuční funkci.

## Určitý integrál — dvě meze

`∫ₐᵇ f(x) dx = [F(x)]ₐᵇ = F(b) − F(a)`

Příklad: `∫₀² x dx = [x²/2]₀² = 2 − 0 = 2`
Příklad: `∫₁² x² dx = [x³/3]₁² = 8/3 − 1/3 = 7/3 ≈ 2,33`

**Nejčastější chyba:** horní mez je proměnná `x`. Pak `F(x) = ∫₀ˣ f(t) dt` a do výsledku dosadíš `x` — nedostaneš číslo, ale funkci. Proto se v integrálu používá jiné písmeno (`t`), aby se to nepletlo.

## Trik, který použiješ dvakrát: „doplň plochu na 1“

Hustota musí mít celkovou plochu 1. Konstanta `k` se proto počítá jako rovnice:

`∫₀² k·x dx = k·[x²/2]₀² = k·2 = 1` → **`k = 1/2`**

Postup vždy stejný: spočítej integrál s `k`, polož rovno 1, vyřeš.

## Kontroly, které odhalí chybu

- `F(0) = 0` a `F(horní mez) = 1`.
- F je neklesající — její derivace je hustota, a ta je nezáporná.
- Pravděpodobnost intervalu musí vyjít mezi 0 a 1.
- Určitý integrál vychází kladný, když je f ≥ 0 a dolní mez < horní.

## Cvičení

1. `∫₀¹ 3x² dx`
2. `∫₁² x² dx`
3. Najdi `k`: `∫₀¹ k·x² dx = 1`
4. `F(x) = x²/4` na `(0; 2)`. Jaká je hustota `f(x)`?
5. `∫₀² (2 − x) dx`
6. Najdi `k`: `∫₀¹ k·(1 − x) dx = 1`

## Odpovědi

1. `1`
2. `7/3 ≈ 2,33`
3. `k = 3`
4. `f(x) = x/2` (derivace F)
5. `2`
6. `k = 2`

---

Pokračování: [[Z01 - Lekce - Spojitá náhodná veličina]] · [[Z01 - Zápočtový test]]
