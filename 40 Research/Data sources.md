---
type: research
status: dormant
created: 2026-10-31
updated: 2026-10-31
lang: en
tags: [research, data]
---

# Data sources

A thesis dies when the data doesn't exist. Check this list before committing to a topic, not after.

## Czech official

| Source | What's in it | Access |
|---|---|---|
| [ČSÚ](https://www.czso.cz) | population, wages, employment, prices, regional statistics | open, some datasets as CSV/XLSX |
| [ARAD (ČNB)](https://www.cnb.cz/arad) | time series: rates, exchange rates, monetary aggregates | open API |
| [Finanční správa – open data](https://www.financnisprava.cz) | tax statistics, collected revenue by type | open |
| [Justice.cz](https://or.justice.cz) | company financial statements (Sbírka listin) | open, PDF — expect cleaning |
| [CZ-NACE](https://www.czso.cz/csu/czso/klasifikace_ekonomickych_cinnosti_cz_nace) | sector classification | reference |

## International

| Source | What's in it |
|---|---|
| [Eurostat](https://ec.europa.eu/eurostat) | EU-comparable series, good for cross-country comparison |
| [OECD Data](https://data.oecd.org) | tax, labour, productivity |
| [World Bank Open Data](https://data.worldbank.org) | long panels, developing countries |
| [World Values Survey](https://www.worldvaluessurvey.org) | survey microdata, if the topic is behavioural |

## School

- MENDELU library databases (Scopus, Web of Science, ProQuest) — usually reachable only from the school network or VPN.
- Ask the library whether the faculty has an Orbis or Statista licence. If it does, that changes what's feasible.

## Rules for data

1. **Download it once, keep the raw file.** Put it in `70 Attachments/data/` with the download date in the filename.
2. **Write down the exact query or URL** that produced it. In June you will not remember which filter you used.
3. **Never edit the raw file.** Clean it in a separate script or copy.
4. **Note the licence** — some ČSÚ and Eurostat data require attribution in the thesis.

> [!tip] The five-minute test
> Before committing to a topic: find the dataset, download one month of it, and open it. If that takes more than an hour, the topic is probably too expensive for a bachelor thesis.

→ [[Research]]
