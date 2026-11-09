---
type: note
status: active
course: EBC-MA
semester: S3
lang: cs
created: 2026-11-09
updated: 2026-11-09
tags: [exam-prep, vzorce]
---

# Vzorce — Makroekonomie 1

Jeden list na celý kurz: **vzorec → co znamená → na co si dát pozor.** Počítací příklady byly na zápočtových písemkách; e-test u zkoušky je hlavně na teorii a interpretaci, takže u každého vzorce je důležitější vědět, *co se stane, když se pohne jedna veličina*, než bezmyšlenkovitě dosazovat.

Záměrně jeden dlouhý list, ne série not — je to referenční tabulka, ne próza. Značení se může lišit od přednášky; kdyžtak si ho sjednoť tady a dál používej tohle.

**Pozor na dvě záměny v značení.** Přednáška píše výstup `Q` (ne `Y`) a produkční funkci `Q* = T · f(K, L, A)`, kde `T` je technologie a `A` **přírodní zdroje**. Tady je `A` = technologie. Obsah je stejný, symboly ne — na písemce používej to, co je v zadání.

## Symboly

| Symbol | Význam |
|---|---|
| `Y` | reálný produkt (HDP) |
| `Y*` | potenciální produkt |
| `C` | spotřeba domácností — **pozor**, v peněžní části taky `C` = oběživo |
| `I` | investice |
| `G` | vládní výdaje na statky a služby |
| `NX`, `X`, `M` | čistý vývoz, vývoz, dovoz — **pozor**, `M` jinde = peněžní zásoba |
| `T`, `TR` | daně (čisté), transfery |
| `S` | úspory |
| `i`, `r` | nominální a reálná úroková míra |
| `π`, `π^e` | inflace, očekávaná inflace |
| `u`, `u*` | míra nezaměstnanosti, přirozená míra |
| `MB`, `M` | měnová báze, peněžní zásoba |
| `R`, `D` | rezervy bank, vklady |
| `P` | cenová hladina |
| `v` | rychlost oběhu peněz |
| `e`, `ε` | nominální a reálný kurz |
| `A` | technologie (celková produktivita) |
| `K`, `L` | kapitál, práce |
| `c` | mezní sklon ke spotřebě (MPC) |
| `t` | sazba daně z příjmu |
| `m` | mezní sklon k dovozu |
| `δ`, `n`, `g` | odpisy, růst populace, tempo růstu |

## 1. Měření výkonu ekonomiky

| Vzorec | Co znamená | Past |
|---|---|---|
| `Y = C + I + G + NX` | výdajová metoda HDP | dovoz jde do `M`, neodečítá se od `C` |
| `NX = X − M` | čistý vývoz | `C +100`, `M +100` → HDP beze změny |
| `HNP = HDP + čisté prvotní důchody ze zahraničí` | co vydělají rezidenti, ne co se vyrobí na území | HDP = území, HNP = vlastnictví |
| `ČDP = HDP − odpisy` | čistý domácí produkt | hrubý − odpisy, ne − daně |
| `YD = Y − T + TR` | disponibilní důchod | s ním domácnosti hospodaří, ne s `Y` |
| `S = YD − C = Y − T − C` | soukromé úspory | veřejné úspory jsou `T − G` |
| `S + (T − G) = I + NX` | národní úspory = investice + čistý vývoz | identita, platí vždy |
| `reálný = nominální / deflátor × 100` | odnominalizování | deflátor je index, ne procento |
| `deflátor = nominální / reálný × 100` | cenový index celého domácího produktu | Paasche, váhy běžného roku |
| `CPI = koš_t / koš_0 × 100` | spotřebitelský index | Laspeyres, fixní koš, **včetně dovozů** |
| `π = (P_t − P_{t−1}) / P_{t−1} × 100` | inflace | z deflátoru i z CPI vyjde jiná |
| `g = (Y_t − Y_{t−1}) / Y_{t−1} × 100` | tempo růstu | průměr za `n` let: `(Y_t/Y_0)^(1/n) − 1` |
| `HDP na hlavu = Y / počet obyvatel` | úroveň, ne tempo | srovnává se v PPP, ne v kurzu |
| `přidaná hodnota = produkce − mezispotřeba` | produkční metoda | mezistatky se nepočítají dvakrát |
| `u = U / (U + E) = U / LF` | míra nezaměstnanosti | `LF` je pracovní síla, ne populace |
| `participace = LF / populace 15–64` | ochota pracovat | roste → `u` může vzrůst i při růstu `E` |

Tři metody musejí dát totéž: výdajová (`C+I+G+NX`), důchodová (mzdy + renty + úroky + zisky + odpisy + nepřímé daně − dotace), produkční (součet přidaných hodnot).

## 2. AS-AD a rovnováha

| Vzorec | Co znamená | Past |
|---|---|---|
| `AD = C + I + G + NX` | agregátní poptávka, klesá | klesá kvůli efektu bohatství, úrokovému a kurzovnímu |
| `Y = AD` | krátkodobá rovnováha | v dlouhém období `Y = Y*` |
| `mezera výstupu = (Y − Y*) / Y* × 100` | odchylka od potenciálu | záporná = recesní, kladná = inflační |
| `π = π^e + γ · (Y − Y*) / Y*` | SRAS v podobě mezery | nabídkový šok = posun `γ`/`π^e`, ne pohyb po křivce |
| `α = 1 / (1 − c)` | jednoduchý výdajový multiplikátor | `c` je MPC, `1 − c` je MPS |
| `α = 1 / (1 − c(1 − t))` | s daní z příjmu | daň tlumí multiplikátor |
| `α = 1 / (1 − c(1 − t) + m)` | s daní i dovozem | dovoz je další únik |
| `ΔY = α · ΔA` | celkový efekt autonomní změny | `A` = autonomní výdaje |
| `ΔY = −c · α · ΔT` | daňový multiplikátor (paušální daň) | záporné znaménko: vyšší daň sníží `Y` |
| `ΔY = c · α · ΔTR` | transferový multiplikátor | slabší než `G`, protože část se uspoří |
| vyrovnaný rozpočet | `ΔG = ΔT` → multiplikátor `1` | **jen při paušální dani**; s `tY` je menší než 1 |

**Posuny:** poptávkový šok hýbe `Y` i `P` stejným směrem, nabídkový opačným. Stagflaci (`Y↓`, `P↑`) umí jen SRAS doleva. Dlouhé období: LRAS je vertikální, změna `M` mění jen `P` a `Y` se vrací na `Y*` — neutralita peněz.

## 3. Fiskální politika

| Vzorec | Co znamená | Past |
|---|---|---|
| `T = T_0 + t · Y` | daně rostou s produktem | proto fungují automatické stabilizátory |
| `saldo = T − G − TR` | rozpočtové saldo | přebytek `+`, deficit `−` |
| `strukturální saldo` | saldo při `Y = Y*` | očištěné o cyklus — to je to, co vláda skutečně nastavila |
| `cyklická složka = saldo − strukturální` | co udělal cyklus | v recesi se deficit zvětší sám |
| `dluh_t = dluh_{t−1} + deficit_t` | dluh je kumulovaný deficit | `deficit` je tok, `dluh` je stav |
| `primární deficit = deficit − úroky` | bez dluhové služby | primární přebytek snižuje dluh i při vysokém `r` |
| `Δb = (r − g) · b − primární přebytek` | dynamika dluhu/HDP (`b`) | když `r > g`, dluh roste sám |
| `crowding out` | `ΔG → Y↑ → MD↑ → i↑ → I↓` | čím citlivější investice na `i`, tím silnější |

## 4. Peníze, banky a inflace

| Vzorec | Co znamená | Past |
|---|---|---|
| `MB = C + R` | měnová báze = oběživo + rezervy | **ne** `C + D` |
| `M = C + D` | peněžní zásoba (M1) = oběživo + vklady | `D` jsou vklady, ne dluhy |
| `cr = C / D` | poměr oběživa k vkladům | roste v krizi (lidé vybírají) |
| `rr = R / D` | míra rezerv | zahrnuje povinné i dobrovolné |
| `m = (1 + cr) / (cr + rr)` | peněžní multiplikátor | `M = m · MB` |
| `m = 1 / rr` | jednoduchý vkladový multiplikátor | platí jen když `cr = 0` a `rr` = povinné rezervy |
| `ΔD = (1 / rr) · ΔR` | kolik vkladů vznikne z rezerv | úvěr peníze **vytvoří**, nevydá cizí rezervy |
| `v = P · Y / M` | rychlost oběhu | kolikrát za rok jedna koruna „obslouží" transakci |
| `M · v = P · Y` | kvantitativní rovnice | identita, ne kauzalita |
| `%ΔM + %Δv ≈ %ΔP + %ΔY` | dynamická verze | při `v` a `Y` fixních jde celé `%ΔM` do inflace |
| `(M/P)^d = L(i, Y)` | poptávka po reálných penězích | `L_i < 0` (vyšší `i` → držet méně), `L_Y > 0` |
| `M/P = L(i, Y)` | rovnováha trhu peněz | `Y↑` → `i↑`; `M↑` → `i↓` |
| `i = r + π^e` | Fisher | přesně: `(1+i) = (1+r)(1+π)` |
| `r = i − π` | reálná úroková míra ex post | ex ante se používá `π^e` |
| `ražebné = ΔMB / P` | příjem z emise peněz | inflační daň = kdo drží hotovost, ten platí |

## 5. Trh práce, nezaměstnanost, Phillips, Okun

| Vzorec | Co znamená | Past |
|---|---|---|
| `W/P = MPL` | poptávka po práci | firma najímá, dokud se reálná mzda rovná produktu práce |
| `MPK = r + δ` | optimální kapitál | `r` je cena kapitálu, `δ` opotřebení |
| `u = U / LF` | míra nezaměstnanosti | nezaměstnaný = hledá práci, ne ten, kdo ji nehledá |
| `u* = frikční + strukturální` | přirozená míra | cyklická = `u − u*` |
| `π = π^e − β(u − u*) + v` | Phillipsova křivka | `v` = nabídkový šok; znaménko u `u` je záporné |
| `π^e = π_{t−1}` | adaptivní očekávání | setrvačná inflace |
| NAIRU | `π = π^e` → `u = u*` | při `v = 0`; jinak se posouvá |
| `(u − u*) = −β · (Y − Y*) / Y*` | Okunův zákon | růst `Y` nad potenciál snižuje `u` |
| `sacrifice ratio` | ztráta HDP v % / snížení inflace o 1 p.b. | čím vyšší, tím dražší dezinflace |
| `W/P`, `Y/L`, `W/(Y/L)` | reálná mzda, produktivita, jednotkové mzdové náklady | mzdy rostou rychleji než produktivita → tlak na ceny |

## 6. Růst

| Vzorec | Co znamená | Past |
|---|---|---|
| `Y = A · F(K, L)` | produkční funkce | `A` je technologie, ne kapitál |
| `Y = A · K^α · L^(1−α)` | Cobb–Douglas | `α` = podíl kapitálu, `1−α` = podíl práce |
| `MPL = (1−α) · Y/L`, `MPK = α · Y/K` | mezní produkty | klesající výnosy z každého vstupu |
| `g_Y = g_A + α·g_K + (1−α)·g_L` | růstové účetnictví | zbytek po vstupech = `g_A` (Solowův zbytek) |
| `ΔK = I − δK` | změna kapitálu | čisté investice = hrubé − odpisy |
| `s·y = (n + δ)·k` | steady state (na hlavu) | `s` = míra úspor, `y = Y/L`, `k = K/L` |
| `s·y = (n + δ + g_A)·k` | s technologickým pokrokem | jinak jen dočasný růst |
| `MPK = n + δ` | zlaté pravidlo | maximalizuje spotřebu ve steady state |
| `t = 70 / g` | pravidlo 70 | `g` v %, `t` v letech do zdvojnásobení |
| konvergence | chudší rostou rychleji | podmíněná: při stejných parametrech |

**Extenzivní** růst = víc vstupů (`K`, `L`). **Intenzivní** = vyšší `A` (produktivita). Dlouhodobě roste jen `Y/L`, ne `Y` z více lidí.

## 7. Otevřená ekonomika

| Vzorec | Co znamená | Past |
|---|---|---|
| `NX = X − M` | čistý vývoz | obchodní bilance, ne celá platební bilance |
| `Y = C + I + G + NX` | HDP v otevřené ekonomice | `NX` může být záporný |
| `S = I + NX` | národní úspory | `S − I` = čistý vývoz = čisté zahraniční půjčky |
| `CA = NX + čisté prvotní důchody + čisté transfery` | běžný účet | `CA = −(KA + FA)` |
| `CA + KA + FA = 0` | platební bilance | vždy vyrovnaná, jen se to dělí jinak |
| `e` (CZK/EUR) | nominální kurz | **vyšší `e` = slabší koruna**; vždy si napiš, co je v čitateli |
| `ε = e · P* / P` | reálný kurz | `ε↑` = reálné oslabení, `ε↓` = reálné zhodnocení |
| `e = P / P*` | absolutní PPP | platí jen na dlouhém období a u obchodovatelného zboží |
| `%Δe ≈ π − π*` | relativní PPP | vyšší domácí inflace → domácí měna oslabuje |
| `i = i* + (E^e − E) / E` | nekrytá úroková parita | domácí sazba = zahraniční + očekávané oslabení |
| `i − i* = forward premium` | krytá parita | jinak jde o arbitráž |
| `|η_X| + |η_M| > 1` | Marshall–Lerner | devalvace zlepší `NX` jen při dostatečné elasticitě |

## 8. Monetární politika

| Vzorec | Co znamená | Past |
|---|---|---|
| `i = r* + π + 0,5(π − π*) + 0,5·(Y − Y*)/Y*` | Taylorovo pravidlo | `r*` = rovnovážná reálná sazba, `π*` = cíl |
| `MB↑ → M↑ → i↓ → I↑, C↑ → Y↑` | transmisní mechanismus | působí se zpožděním, ne hned |
| `i ≈ 0` | likvidní past | měnová politika neúčinná, zbývá fiskální |
| neutralita peněz | dlouhé období: `ΔM` → jen `ΔP` | krátkodobě reálný efekt, dlouhodobě ne |

## 9. Co se plete nejvíc

1. `MB = C + R` vs. `M = C + D`. Báze je oběživo + rezervy; zásoba je oběživo + vklady.
2. Deflátor (Paasche, celý domácí produkt) vs. CPI (Laspeyres, spotřební koš, včetně dovozů). Proto se čísla liší.
3. Nominální vs. reálný kurz. U apreciace si nejdřív řekni, jestli `e` znamená koruny za euro, nebo eura za korunu.
4. Multiplikátor: vždy `1 / (1 − něco)`. To „něco" je součet úniků (úspory, daně, dovoz).
5. Poptávkový šok: `Y` a `P` stejným směrem. Nabídkový: opačným. Stagflace = jen nabídka.
6. `π` vs. `π^e` ve Phillipsově křivce. Posun `π^e` hýbe celou křivkou; `π` je to, co se čte na ose.

## 10. Rychlé kontroly

- `C 500, I 120, G 150, X 200, M 180` → `Y = 790`
- nominální `1100`, deflátor `105` → reálný `1047,6`
- `c = 0,8` → `α = 5`; `ΔG = 10` → `ΔY = 50`
- `cr = 0,2`, `rr = 0,1` → `m = 1,2 / 0,3 = 4`; `MB = 100` → `M = 400`
- `%ΔM = 8`, `%Δv = 0`, `%ΔY = 3` → inflace `5 %`
- `Y = 980`, `Y* = 1000` → mezera `−2 %`, recesní
- `g = 2 %` → zdvojnásobení za `35` let

## Kde to je

- [[EBC-MA]] — sylabus, okruhy, bodování
- [[MA - C02 - Měření HDP a národního důchodu.pdf]] · [[MA - C03 - Rovnováha v modelu AS-AD.pdf]] · [[MA - C04 - Ekonomický růst a hospodářské cykly.pdf]] · [[MA - C05 - Trh peněz.pdf]] · [[MA - C06 - Trh práce a nezaměstnanost.pdf]]
- [[MA - P01 - Úvod, měření výkonu ekonomiky.pdf]] · [[MA - P02 - Model AS-AD.pdf]] · [[MA - P03 - Růst a hospodářské cykly.pdf]] · [[MA - P04 - Peníze a inflace.pdf]] · [[MA - P05 - Trh práce a nezaměstnanost.pdf]]
- [[Písemka 1 - patnáctiminutový drill]] — stejná látka, ale jen C02–C05 a na 15 minut
- [[Reading week - co umět]] — co z reading weeku ano a co ne
