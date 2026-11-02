---
type: chat
status: archived
created: 2026-10-31
session: session-4a670bf6-9df4-439c-9d87-29f4555a8e30
turns: 10
messages: 21
tags: [chat]
---

# chci se začít učit na

> Exported from DeepSeek Harness on 2026-11-01. Reasoning traces and tool payloads are omitted; tool calls appear as a one-line summary.

## You · 21:30

chci se začít učit na statistiku

## Assistant · 21:34

*tools: pwsh, read, load_workspace_dependencies, glob*
Mám kontext — vault, předmět i oficiální podklady. Teď postavím plán a startovní diagnostiku.

## Assistant · 21:35

*tools: write, edit, pwsh, read*
Hotovo — postavil jsem to na oficiálních podkladech, ne na odhadu.

## Co jsem zjistil

Ze [[ST - A - Informace k zápočtovému testu.pdf|informací k zápočtovému testu]] a [[ST - A - Harmonogram semestru.pdf|harmonogramu]] plyne pár věcí, které mění priority:

- **Test je 16.–22. 11., 30 bodů, minimum 15.** Do té doby 16 dní, z toho reading week (2.–8. 11.) je jediný volný blok.
- **16 z 30 bodů = normální rozdělení + intervalové odhady** (4 + 5 + 4 + 3). To je zároveň nejnovější látka. Kdo tohle umí, má zápočet.
- **Testování hypotéz na zápočtovém testu není** — ani jeden t-test, ANOVA ani Kruskal-Wallis. To je až e-test a ústní. Do 22. 11. na to nešahat, je to nejčastější způsob, jak promarnit reading week.

## Co jsem založil

- [[Z01 - Zápočtový test]] — rozpis bodů po částech, plán den po dni do 15. 11., pravidla, která rozhodují body (interpretace celou větou, `n` nahoru, kvantily z Gretlu) a místo na „Co neumím“.
- [[Z01 - Diagnostika]] — 8 příkladů na 40 minut ve stejném složení jako test, s řešením na konci. Ukáže, kde reálně jsi, místo abys začal od stránky 1 a zjistil to za týden.
- V [[EBC-ST]] jsem doladil termíny zápočtu — v poznámce byly dva prázdné placeholdery „1. část / 2. část“, ale test je jeden, s dvěma opravnými termíny.

## První krok: dnes večer nebo zítra

Diagnostika, 40 minut, kalkulačka a vzorcový list. Výsledek si zapisuj průběžně — podle bodů se rozhodne, jestli jedeš plán, nebo potřebuješ blok 1–3 dohnat dřív.

Dvě věci od tebe potřebuju, ať plán sedí na tebe:

1. **Kolik máš reálně času denně?** Počítal jsem s hodinou; při 20 minutách denně se normální rozdělení a odhady nestihnou v tomhle rozsahu.
2. **Co ti z minula sedělo a co ne?** Pravděpodobnost (kombinatorika) je pro většinu lidí největší kámen — pokud je to tvůj případ, dám jí víc prostoru.

Až mi řekneš, jak jsi dopadl, udělám ti k prvnímu bloku výpočtový list: vzorce, tři vzorové příklady a pět příkladů z tvé sbírky k nim.

## You · 21:39

začni mi pokládat otázky ,dle mé úspěšnosti se pak přesuň k dál nebo se mnou opakuj, v případě úplného neporozumění se přesuneme na krátkou lekci

## Assistant · 21:39

Dobře. Budu se ptát po jednom příkladu, hodnotit 0–2 b a podle toho zpomalit, zrychlit, nebo zastavit a vysvětlit. Odpovídej klidně jen výsledkem a jednou větou — postup piš, jen když si nejsi jistý. Když nevíš, napiš „nevím“, to je taky informace.

Začínáme na popisné statistice, protože je to největší blok testu (5 b) a nejrychleji se na ní pozná, kde jsi.

---

**Otázka 1 — popisná statistika, úroveň (2 b)**

U pěti nabití elektromobilu jsi naměřil dojezd v km:

`210 · 215 · 205 · 220 · 340`

**a)** Vypočítej průměr a medián.
**b)** Která z těch dvou hodnot lépe vystihuje „typický dojezd“, a proč?

## You · 21:44

215 je medián a 238 průměr ,medián je jako měřítko užitečnější protože průměr je posunut extrémní hodnotou

## Assistant · 21:44

2/2. Přesně tak — medián je robustní, průměr táhne ten jeden outlier. Jdeme dál, na variabilitu.

---

**Otázka 2 — variabilita (3 b)**

Stejná data: `210 · 215 · 205 · 220 · 340`, průměr 238 km.

**a)** (2 b) Vypočítej rozptyl a směrodatnou odchylku — podle vzorců ze vzorcového listu, tedy s dělením `n`.
**b)** (1 b) Vypočítej variační koeficient a řekni, k čemu je dobrý, když už mám směrodatnou odchylku.

## You · 21:53

rozptyl je 2626 ,odchylka cca 51,2 , variační koeficient cca 0,215 ,variační koeficient je občas užitečnejší než směrodatná odchylka protože je konzistentní pro malá i velká čísla

## Assistant · 21:53

3/3. Jen zpřesním tu větu: Vx je **bez jednotky**, takže se dá srovnávat variabilita souborů s jinými jednotkami nebo jinou úrovní (mzdy v Kč vs. hmotnost v kg) — 0,215 znamená, že směrodatná odchylka je 21,5 % průměru. To „konzistentní pro malá i velká čísla“ je správný instinkt, ale přesně je to ta bezrozměrnost.

Skóre 5/5. Teď pravděpodobnost — tam se láme nejvíc lidí, tak uvidíme.

---

**Otázka 3 — klasická pravděpodobnost (3 b)**

V bedně je 8 bílých a 6 černých koulí. Vytáhneš tři koule **bez vracení**.

**a)** (2 b) Jaká je pravděpodobnost, že právě dvě z nich jsou bílé?
**b)** (1 b) Jaká je pravděpodobnost, že je mezi nimi aspoň jedna bílá?

## You · 22:15

a) 0,4615 b) cca 0,846

## Assistant · 22:15

2 z 3. První část správně (0,4615), druhá ne — a tipuju, že jsi odečetl pravděpodobnost, že jsou **všechny tři bílé**: 56/364 = 0,154. Jenže doplněk k „aspoň jedna bílá“ není „všechny bílé“, ale **„žádná bílá“**, tedy všechny tři černé:

`P = 1 − C(6,3)/C(14,3) = 1 − 20/364 = 0,945`

Vždycky si nejdřív řekni, co je přesný opak jevu, a teprve pak počítej. Zkus to hned na jiných číslech, ať to není jen oprava.

---

**Otázka 4 — stejný princip, jiná čísla (2 b)**

V košíku je 5 jablek a 7 hrušek. Vytáhneš čtyři kusy bez vracení.

**a)** (1 b) Pravděpodobnost, že mezi nimi je aspoň jedno jablko.
**b)** (1 b) Pravděpodobnost, že jsou právě dvě jablka a dvě hrušky.

## You · 22:23

a) cca 0,93 b) cca 0,42

## Assistant · 22:23

2/2, skóre 9/10. Teď podmíněná pravděpodobnost — 3 b v testu a jediná část, kde se body ztrácejí na logice, ne na počtech.

---

**Otázka 5 — podmíněná pravděpodobnost (3 b)**

Odebíráš díly od dvou dodavatelů. **Dodavatel A** dodává 70 % dílů a 3 % jeho dílů jsou zmetky. **Dodavatel B** dodává 30 % dílů a 8 % jeho dílů jsou zmetky.

**a)** (1 b) Jaká je pravděpodobnost, že náhodně vybraný díl je zmetek?
**b)** (1 b) Vybraný díl je zmetek. S jakou pravděpodobností pochází od dodavatele B?
**c)** (1 b) Který dodavatel je „horší“ a co bys s tím dělal? Jedna věta.

## You · 22:26

a) 0,045 b) 0,53333 c) jednoznačně druhý ,pravděpodobně bych odebíral více od prvního

## Assistant · 22:26

3/3, skóre 12/13. Přesně tak — B je horší v podílu zmetků (8 % vs. 3 %), přesun objemu k A je správná reakce.

Teď náhodná veličina zadaná tabulkou. Je to častý tvar té tříbodové úlohy a testuje, jestli umíš E(X) a D(X) od definice, ne jen nazpaměť vzorec pro binomické.

---

**Otázka 6 — diskrétní NV tabulkou (3 b)**

Prodavačka obslouží za hodinu X zákazníků:

| x | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| P(X = x) | 0,1 | 0,3 | 0,4 | 0,2 |

**a)** (1 b) Vypočítej E(X).
**b)** (1 b) Vypočítej D(X) a směrodatnou odchylku.
**c)** (1 b) Jaká je pravděpodobnost, že za hodinu obslouží **víc než průměr**?

## You · 22:28

co znamená E(X)?

## Assistant · 22:28

To je dobrá zastávka — bez toho se to dál sype. Krátká lekce, dvě minuty.

**E(X) = střední hodnota.** Není to „nejpravděpodobnější hodnota“. Je to **vážený průměr hodnot, kde váhou je pravděpodobnost**:

`E(X) = Σ x · P(X = x)`

Představ si, že tu hodinu zopakuješ tisíckrát. E(X) je průměrný počet zákazníků na hodinu z těch tisíců hodin. Proto se do něj započítá i hodnota 3, i když nastane jen ve 20 % případů — jen s váhou 0,2.

A druhá věc, kterou budeš potřebovat hned: **D(X) je průměrná čtvercová odchylka od E(X)** — tedy „jak moc to kolem toho průměru skáče“. Prakticky se počítá zkratkou:

`D(X) = E(X²) − [E(X)]²`

kde `E(X²) = Σ x² · P(X = x)`, tedy stejný vážený průměr, jen s druhými mocninami.

---

**Zpátky k otázce 6.** Zkus to teď s tímhle:

**a)** `E(X) = 0·0,1 + 1·0,3 + 2·0,4 + 3·0,2 = ?`

Když dopočítáš a), pošli i b) a c) — jsou to jen dvě další dosazení do stejného principu. Kdyby něco nesedělo, řekni kde.

## You · 22:37

a) 1,7 b) 0,81 c) 0,6

## Assistant · 22:37

3/3, skóre 15/16. E(X) i D(X) máš. Teď spojitá veličina — tam je typický testový úkol „najdi konstantu, aby to byla hustota“.

---

**Otázka 7 — spojitá NV (3 b)**

Náhodná veličina X má hustotu

`f(x) = k·x` pro `x ∈ (0; 2)`, jinak `f(x) = 0`.

**a)** (1 b) Urči konstantu k.
**b)** (1 b) Urči distribuční funkci F(x) na intervalu (0; 2).
**c)** (0,5 b) Vypočítej P(0,5 < X < 1,5).
**d)** (0,5 b) Vypočítej E(X).

## You · 22:38

to budu potřebovat vysvětlit do detailu

## Assistant · 22:38

Dobře, tohle je přesně ten moment na lekci. Vysvětlím to na tvém příkladu celé a na konci dostaneš vlastní.

## 1. Hustota není pravděpodobnost

`f(x)` samo o sobě **není** pravděpodobnost. Pravděpodobnost je **plocha pod křivkou** nad daným intervalem. Z toho plynou dvě věci, které lidi pletou:

- Hustota může být větší než 1 (klidně 3 nebo 50). Pravděpodobnost ne, ta je vždy 0–1.
- Pravděpodobnost jediného bodu je nula: `P(X = 1,5) = 0`, protože plocha nad bodem je nulová. Proto se vždycky ptáme na interval.

A jediné dvě podmínky, které musí hustota splnit:

1. `f(x) ≥ 0` všude (nemůže být záporná).
2. Celá plocha pod křivkou je 1 — něco se stát musí.

## 2. Konstanta k = „doplň plochu na jedničku“

Zadání `f(x) = k·x` na `(0; 2)` znamená, že tvar znáš, ale nevíš, jak je vysoký. k dopočítáš z té druhé podmínky:

`∫₀² k·x dx = k·[x²/2]₀² = k·(4/2) = 2k = 1` → **`k = 1/2`**

Takže `f(x) = x/2` na `(0; 2)`. Kontrola: je to trojúhelník se základnou 2 a výškou 1, plocha `2·1/2 = 1`. Sedí.

## 3. Distribuční funkce F(x) = „kolik je nasčítáno do x“

Definice: `F(x) = P(X ≤ x) = ∫₋∞ˣ f(t) dt` — plocha od mínus nekonečna do x. Po částech:

- `x ≤ 0`: ještě nic → `F(x) = 0`
- `0 < x < 2`: `F(x) = ∫₀ˣ t/2 dt = x²/4`
- `x ≥ 2`: už všechno → `F(x) = 1`

Vlastnosti, které musíš umět obhájit: F je **neklesající**, jde od 0 do 1, a `F(2) = 1` (kontrola, že máš správné k).

## 4. Pravděpodobnost intervalu = rozdíl F

`P(0,5 < X < 1,5) = F(1,5) − F(0,5) = 2,25/4 − 0,25/4 = 0,5`

Proč rozdíl: je to plocha mezi 0,5 a 1,5, a F(1,5) je plocha do 1,5, F(0,5) plocha do 0,5. Odečteš, co nechceš.

## 5. E(X): stejný princip jako u diskrétní, jen suma → integrál

U diskrétní: `Σ x·P(x)`. U spojité je pravděpodobnost „rozmazaná“ do hustoty, takže suma přejde v integrál:

`E(X) = ∫₋∞^∞ x·f(x) dx = ∫₀² x·(x/2) dx = ∫₀² x²/2 dx = [x³/6]₀² = 8/6 = 4/3 ≈ 1,333`

Intuice, která ti to podrží: **E(X) je těžiště plochy pod hustotou.** Kdybys tu plochu vystřihl z papíru, v 1,333 by se převážila na špičce jehly. Dává smysl, že to není 1 (střed intervalu) — plocha je víc nakupená vpravo.

Pro úplnost rozptyl: `E(X²) = ∫₀² x²·(x/2) dx = [x⁴/8]₀² = 2`, takže `D(X) = 2 − (4/3)² = 2/9 ≈ 0,222`.

## 6. Checklist do testu

Když v zadání vidíš „hustota“, čekají se čtyři kroky v tomhle pořadí: **k → F(x) → pravděpodobnost intervalu → E(X)**. Když vidíš „distribuční funkce“, jde se opačně: zderivuj ji na hustotu, nebo jen dosazuj do F.

---

**Teď ty, stejný typ, jen jiný tvar (2 b):**

`f(x) = k·(2 − x)` pro `x ∈ (0; 2)`, jinak 0.

**a)** Urči k.
**b)** Urči F(x) na (0; 2).
**c)** Vypočítej P(X > 1).

Když budeš chtít, udělám z téhle lekce poznámku do vaultu, ať to máš na opakování před testem.
