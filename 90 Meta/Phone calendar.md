---
type: note
status: active
created: 2026-11-30
updated: 2026-11-30
lang: cs
tags: [meta, calendar, phone]
---

# Phone calendar

Dva soubory, dva kalendáře. Ne jeden velký, ve kterém se ztratí školní termíny mezi fokus bloky.

## Co importovat

| Soubor | Kalendář | Co v něm je |
|---|---|---|
| `90 Meta/school-calendar.ics` | **School – DSH** | zápočty, zkoušky, odevzdání; 7 událostí, 15 upozornění |
| `90 Meta/focus-calendar.ics` | **DSH – fokus** | denní fokus 17:00, shutdown 21:30, týdenní reset v neděli 18:00 |

Oba soubory mají stabilní UID. Když je importuješ znovu, události se aktualizují, nezdvojí se.

## Android / Google Calendar

1. **Soubor dostat do telefonu** — přes Telegram, e-mail nebo Google Drive. Otevři ho v Google Calendar a potvrď import.
2. **Oprávnění:** Nastavení → Aplikace → Kalendář → Oznámení → povolit. Zkontroluj kanál „Kalendář" a zvuk.
3. **Výchozí připomínky:** Google Calendar → Nastavení → Obecné → Výchozí oznámení:
   - událost: 1 den předem + 1 hodinu předem,
   - celodenní: 1 den předem v 9:00.
   (U importovaných událostí rozhodují VALARM přímo v souboru.)
4. **Widget:** na domovskou obrazovku přidej widget Kalendáře „Rozvrh" nebo „Měsíc". Co nevidíš, to pro ADHD neexistuje.
5. **Sociální sítě:** vypni notifikace; nech jen volání a zprávy od lidí, které potřebuješ. Focus režim nastav na studijní blok.
6. **Budík vs. kalendář:** kalendářní notifikace je připomínka, ne budík. Pro tvrdý start používej budík.

## iPhone

1. Otevři `.ics` v aplikaci Kalendář a potvrď přidání.
2. **Nastavení → Kalendář → Oznámení** → povolit; zkontroluj zvuk a „Oznámení kalendáře".
3. V aplikaci Kalendář → Kalendáře → vyber importovaný kalendář → **Výchozí upozornění**.
4. Přidej widget Kalendáře na plochu.
5. V Focus režimu nastav, které aplikace a lidé mohou rušit.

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
```

Když chceš změnit fokus bloky:

```bash
python3 "90 Meta/tools/focus_calendar.py"
```

Pak soubor znovu importuj. UID zůstávají stejná, takže se nic nezdvojí.

## Když notifikace nechodí

- Zkontroluj, že je kalendář v telefonu opravdu synchronizovaný (ne jen stažený soubor).
- Otevři událost → zkontroluj, že má upozornění.
- Zkontroluj, že kalendář není skrytý a že má povolená oznámení.
- U Androidu zkontroluj, že aplikace není v režimu spánku / optimalizaci baterie.
- U iPhone zkontroluj Focus a souhrn oznámení.

→ [[Setup]] · [[Dnes]] · [[Job radar]]
