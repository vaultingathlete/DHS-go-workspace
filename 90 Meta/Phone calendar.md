---
type: note
status: active
created: 2026-11-30
updated: 2026-11-30
lang: cs
tags: [meta, calendar, phone]
---

# Phone calendar

Dva kalendáře. Ne jeden velký, ve kterém se ztratí školní termíny mezi fokus bloky.

## Přímá synchronizace

Google Calendar je nastavený přímo přes API:

| Kalendář | Co v něm je |
|---|---|
| **School – DSH** | zápočty, zkoušky, odevzdání; 7 událostí s popup upozorněními |
| **DSH – fokus** | denní fokus 17:00, shutdown 21:30, týdenní reset v neděli 18:00 |

Na telefonu je jen zapni v Google Calendar → nastavení kalendářů. Nemusíš importovat žádný soubor.

`school-calendar.ics` a `focus-calendar.ics` zůstávají jako záloha pro případ, že by přímý sync vypadl.

## Když token vyprší

Google app běží v Testing režimu, takže refresh token může po ~7 dnech vypršet. Denní přehled tě na to upozorní. Obnovení:

```bash
node .tools/gcal-auth.mjs
```

Pak znovu:

```bash
node .tools/gcal-sync.mjs
node .tools/gcal-focus-sync.mjs
```

## Android / Google Calendar

1. Otevři Google Calendar → **Nastavení → Kalendáře** a zapni **School – DSH** i **DSH – fokus**.
2. **Oprávnění:** Nastavení → Aplikace → Kalendář → Oznámení → povolit. Zkontroluj kanál „Kalendář" a zvuk.
3. **Výchozí připomínky:** Google Calendar → Nastavení → Obecné → Výchozí oznámení:
   - událost: 1 den předem + 1 hodinu předem,
   - celodenní: 1 den předem v 9:00.
   (U našich událostí rozhodují reminder overrides přímo z API.)
4. **Widget:** na domovskou obrazovku přidej widget Kalendáře „Rozvrh" nebo „Měsíc". Co nevidíš, to pro ADHD neexistuje.
5. **Sociální sítě:** vypni notifikace; nech jen volání a zprávy od lidí, které potřebuješ. Focus režim nastav na studijní blok.
6. **Budík vs. kalendář:** kalendářní notifikace je připomínka, ne budík. Pro tvrdý start používej budík.

## iPhone

1. V Kalendáři zapni Google účet a kalendáře **School – DSH** a **DSH – fokus** (nebo použij aplikaci Google Calendar).
2. **Nastavení → Kalendář → Oznámení** → povolit; zkontroluj zvuk a „Oznámení kalendáře".
3. V aplikaci Kalendář → Kalendáře → vyber kalendář → **Výchozí upozornění**.
4. Přidej widget Kalendáře na plochu.
5. V Focus režimu nastav, které aplikace a lidé mohou rušit.

## Záložní import `.ics`

Když se kalendáře v telefonu neobjeví, otevři v telefonu `school-calendar.ics` a `focus-calendar.ics` (jsou v Telegramu) a importuj je. UID jsou stabilní, takže se nezdvojí.

## Co je v souborech za upozornění

- **Časované události:** 1 den předem, 2 hodiny předem, 15 minut předem.
- **Celodenní termíny:** den předem v 9:00 a v 18:00.
- **Fokus:** 10 minut předem a v čase startu.
- **Shutdown:** 5 minut předem a v čase startu.
- **Týdenní reset:** 15 minut předem a v čase startu.

## Údržba

Když se změní `90 Meta/Kalendář.yaml`:

```bash
python3 .tools/vault-ics.py
python3 .tools/vault-ics.py --json
node .tools/gcal-sync.mjs
```

Když chceš změnit fokus bloky, uprav `.tools/gcal-focus-sync.mjs` a spusť:

```bash
node .tools/gcal-focus-sync.mjs
```

Když chceš obnovit záložní `.ics` soubory:

```bash
python3 "90 Meta/tools/focus_calendar.py"
python3 .tools/vault-ics.py
```

UID zůstávají stejná, takže se nic nezdvojí.

## Když notifikace nechodí

- Zkontroluj, že je kalendář v telefonu opravdu synchronizovaný (ne jen stažený soubor).
- Otevři událost → zkontroluj, že má upozornění.
- Zkontroluj, že kalendář není skrytý a že má povolená oznámení.
- U Androidu zkontroluj, že aplikace není v režimu spánku / optimalizaci baterie.
- U iPhone zkontroluj Focus a souhrn oznámení.

→ [[Setup]] · [[Dnes]] · [[Job radar]]
