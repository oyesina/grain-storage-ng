# Nigeria Grain Storage: Leaking Granary & Rumbu

**Free, open, phone-first tools that show where Nigeria's grain is lost after harvest, and help farmers decide whether storing grain pays.**

[![Live: Leaking Granary](https://img.shields.io/badge/live-Leaking%20Granary-14213D)](https://oyesina.github.io/grain-storage-ng/)
[![Live: Rumbu](https://img.shields.io/badge/live-Rumbu-C62828)](https://oyesina.github.io/grain-storage-ng/rumbu/)
[![Data: CSV](https://img.shields.io/badge/data-CSV-1F5FAD)](data/)
![No build step](https://img.shields.io/badge/build-none%20(static%20HTML)-4A5672)

Part of the **Data Appreciation** series by Oyesina Oyerinde: helping ordinary people understand why data matters in everyday life, public policy and social development.
Companion article: [IoT Sensors for Real-Time Grain Storage Monitoring: How Data Can Stop Nigeria's Harvest from Spoiling in the Store](https://medium.com/@oyesinaoyerinde/iot-sensors-for-real-time-grain-storage-monitoring-how-data-can-stop-nigerias-harvest-from-ba917448293f)

---

## Contents

- [Why this exists](#why-this-exists)
- [The two apps](#the-two-apps)
  - [Nigeria's Leaking Granary](#1-nigerias-leaking-granary)
  - [Rumbu: store or sell?](#2-rumbu-store-or-sell)
- [Key findings](#key-findings)
- [Data sources](#data-sources)
- [Repository structure](#repository-structure)
- [Run it locally](#run-it-locally)
- [Rebuild the data](#rebuild-the-data)
- [Deployment](#deployment)
- [Limitations](#limitations)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Privacy](#privacy)
- [Licence and citation](#licence-and-citation)

---

## Why this exists

In 2020 Nigeria harvested about **29 million tonnes** of maize, rice, sorghum and millet and lost an estimated **4.1 million tonnes** of it after harvest (APHLIS). Much of that loss happens in storage, in sacks and stores where nobody measures anything. Meanwhile, the national strategic grain reserve has about 1.3 million tonnes of silo space, and the last public stock figure dates from mid-2023.

This repository turns the public data that does exist into two things people can use on a phone:

1. a **visual explainer** of where grain leaks, state by state, and
2. a **decision tool** that tells a farmer, trader or cooperative whether storing grain is likely to pay.

## The two apps

### 1. Nigeria's Leaking Granary

**Live:** https://oyesina.github.io/grain-storage-ng/

| Opening animation | State map |
|---|---|
| <img src="docs/images/granary-splash.png" width="260" alt="A sack of grain draining 4.1 million tonnes into a red pile"> | <img src="docs/images/granary-map.png" width="260" alt="Tile map of Nigerian states shaded by grain lost"> |

- **Opening animation:** a sack of 29.1 million tonnes of grain, one dot per 20,000 t, drains 4.1 million tonnes into a pile. It plays once per visit and can be skipped or replayed.
- **State tile map:** all 36 states plus the FCT. Switch crop (maize, rice, sorghum, millet or all), year (2020 or 2022) and view (*tonnes lost* or *share lost*). Tap a state for its crop breakdown.
- **Top 10 states** by grain lost.
- **Where maize is lost:** field, drying, threshing, transport and household storage.
- **National reserve:** each published stock figure measured against 1.3 million t of capacity, plus the 29 named federal silos and their reported status.

### 2. Rumbu: store or sell?

**Live:** https://oyesina.github.io/grain-storage-ng/rumbu/
*Rumbu* is Hausa for *granary*. Phase 1 uses only real, public data.

| Store or sell | Past seasons | Public silos |
|---|---|---|
| <img src="docs/images/rumbu-verdict.png" width="220" alt="Sell now versus store comparison with sacks"> | <img src="docs/images/rumbu-store-or-sell.png" width="220" alt="Typical price change chart with break-even line"> | <img src="docs/images/rumbu-public-silos.png" width="220" alt="Map of federal silos by status"> |

- **Store or sell.** The user enters crop, state, number of 100 kg bags, today's price, the price they expect later and their storage costs. Rumbu adds the likely storage loss from APHLIS, adjustable with a slider. It then shows:
  - selling now vs storing, drawn as sacks with lost ones in red,
  - the **break-even price** storing must reach,
  - a plain verdict.
- **What past seasons show.** For a chosen market, start month (September to December) and storage length (1–9 months), Rumbu shows the **typical price change** in past seasons and the range covering 6 in 10 seasons. It also says how often prices rose enough to beat the user's break-even. This uses real WFP wholesale prices from 15 markets in 13 states.
- **Public silos.** A state map coloured by silo status: 8 reported working, 12 not working or only partly, 9 being built or with no status reported. Below it, the published reserve stock snapshots.
- **My store (Phase 2 preview).** A clearly labelled **sample** of the store alerts planned for Phase 2.

## Key findings

| Finding | Value | Source |
|---|---|---|
| Grain lost after harvest, 2020 (maize, rice, sorghum, millet) | ≈ 4.1 million t (14.2%) | APHLIS |
| State losing the most grain, 2020 | Niger, ≈ 284,000 t | APHLIS |
| Range of loss rates across states (all four crops) | ≈ 12% to 17% | APHLIS (modelled by climate zone) |
| Typical wholesale price change, November → May | Maize +24%, millet +23%, rice +17%, sorghum +8% | WFP, 15 markets, 2003–2023 |
| Sorghum stored from October (Giwa market, to March) | Typical change −14% | WFP |
| Federal silos reported working | 8 of 29 named (33 in total) | ThisDay 2024, Daily Trust 2023 |
| Latest public reserve stock figure | Below 150,000 t (July 2023) | Daily Trust |

## Data sources

| Dataset | Used for | Coverage | Notes |
|---|---|---|---|
| [APHLIS](https://www.aphlis.net/en/data/tables/dry-weight-losses/NG/all-crops/2020?metric=tns): African Postharvest Losses Information System | Losses by state, crop and stage | 2020, 2022; 36 states + FCT | Modelled estimates, not field measurements |
| [WFP food prices for Nigeria](https://data.humdata.org/dataset/wfp-food-prices-for-nigeria) (HDX) | Rumbu's past price changes | Aug 2003–Jan 2023 (rice from 2014), wholesale per 100 kg, 15 markets | Nominal naira, so inflation is included |
| [Daily Trust, 24 Jul 2023](https://dailytrust.com/amid-shrinking-reserves-concerns-mount-over-tinubus-directives-on-grains/) | Silo count, capacity, stock levels | 2021–2023 | Partly from unnamed sources |
| [ThisDay, 8 Mar 2024](https://thisdaylive.com/index.php/2024/03/08/state-of-nigerias-food-reserves) | Silo status and management | 2023 report | Cites a government/AGRA report |
| [DAI working paper for the EC, 2019](https://capacity4dev.europa.eu/media/90210/download/b735441f-e655-4845-9754-389fd7006afd_en) | Historical stock | 2009, 2014 | |
| [Cadre Harmonisé, Jul 2026](https://agrhymet.cilss.int/wp-content/uploads/2026/07/CH-FICHE-COMMUNICATION-JUIN-2026_english.pdf) | National food-insecurity context | Jun–Aug 2026 projection | National total only |

The cleaned CSVs are in [`data/`](data/). [`data/README.md`](data/README.md) gives the columns, derivations and caveats.

## Repository structure

```
grain-storage-ng/
├── index.html                  # Nigeria's Leaking Granary (single self-contained page)
├── og.png                      # Share preview image (WhatsApp, X, LinkedIn)
├── rumbu/
│   ├── index.html              # Rumbu app (single self-contained page)
│   └── og.png                  # Rumbu share preview
├── data/
│   ├── index.html              # Download page for the data files
│   ├── README.md               # Columns, sources, caveats
│   ├── aphlis_state_postharvest_losses.csv
│   ├── grain_reserve_stock.csv
│   ├── grain_reserve_silos.csv
│   └── national_context.csv
├── scripts/
│   └── build_rumbu_price_changes.py   # Rebuilds Rumbu's price-change table from the WFP CSV
├── docs/
│   └── images/                 # Screenshots used in this README
├── README.md
├── ARCHITECTURE.md             # How the apps are built
└── DESIGN.md                   # Visual and interaction design system
```

## Run it locally

No build step and no dependencies. Every page is plain HTML, CSS and JavaScript.

```bash
git clone https://github.com/oyesina/grain-storage-ng.git
cd grain-storage-ng
python3 -m http.server 8000
# open http://localhost:8000/ and http://localhost:8000/rumbu/
```

Opening `index.html` straight from disk also works. A local server is closer to how GitHub Pages serves the site.

## Rebuild the data

**Rumbu price history.** Download `wfp_food_prices_nga.csv` from the [HDX dataset page](https://data.humdata.org/dataset/wfp-food-prices-for-nigeria) in a browser, then:

```bash
pip install pandas numpy
python scripts/build_rumbu_price_changes.py wfp_food_prices_nga.csv season.json
```

Replace the object after `const SEASON =` in `rumbu/index.html` with the contents of `season.json`. The script prints the November→May headline figures so you can sanity-check the result. The method is explained in the script's docstring and in [ARCHITECTURE.md](ARCHITECTURE.md#rumbu-past-seasons-method).

**APHLIS losses.** These come from the APHLIS dry-weight loss downloads (tonnes and percent, all crops) for 2020 and 2022. The derived `implied_production_tonnes` column is `loss_tonnes ÷ loss_pct × 100`. For 2020, the state rows add up exactly to APHLIS's published national totals for all four crops.

## Deployment

The site is served by **GitHub Pages** from the `main` branch, root folder (Settings → Pages → Deploy from a branch → `main` / root). Any commit to `main` goes live within a minute or two.

## Limitations

- **Losses are modelled, not measured.** APHLIS assigns loss rates by crop and climate zone, so most states share the same rate. Differences in tonnes mostly reflect how much a state grows.
- **2022 APHLIS maize production looks like a carried-over placeholder** (7.886 million t, the same as 2013 and 2016–2018). The apps flag 2022 and default to 2020.
- **Price history ends in January 2023** for the wholesale series. Newer WFP prices exist only for a few north-east markets in small retail measures, so they aren't used.
- **Some markets have few seasons.** Rumbu warns when a figure rests on fewer than 10 market-seasons, and falls back to all markets pooled when there are fewer than 3.
- **Reserve figures disagree between sources**, and no silo-level stock data is published. Four of the 33 federal silos aren't named in any source found.
- **Not financial advice.** Past seasons are a guide, not a forecast.

## Roadmap

- [x] **Phase 0:** Leaking Granary explainer, open data, share previews
- [x] **Phase 1:** Rumbu store-or-sell calculator, past price seasons and public silo scorecard
- [ ] **Phase 2:** weekly store check-ins by WhatsApp/USSD for cooperatives, replacing modelled loss rates with measured ones
- [ ] **Phase 3:** low-cost heat, damp and CO₂ sensors in pooled stores, with alerts in Hausa, Yoruba, Igbo and English
- [ ] Newer price data (2023 onwards) as it becomes available
- [ ] Measured, anonymous state-level loss map built from Phase 2/3 data

## Contributing

Corrections and new public data are very welcome.

- **Found a wrong number or a newer source?** Open an issue with the figure, the source link and its date.
- **Code changes:** keep pages self-contained (no build step), test at 390 px and 1280 px width, and keep every figure traceable to a source listed in `data/README.md`.
- **Design changes:** follow [DESIGN.md](DESIGN.md), especially the honesty rules for charts.

## Privacy

Neither app collects, sends or stores personal data on a server. Rumbu remembers form entries on the user's own device (browser `localStorage`) for convenience. There are no analytics, cookies or trackers. Google Fonts is the only third-party request.

## Licence and citation

No licence file has been added yet. Until one is, all rights are reserved by the author. The underlying datasets keep their own terms: see each source's page, including the HDX dataset page for the WFP prices.

**Suggested citation:**
> Oyerinde, O. (2026). *Nigeria Grain Storage: Leaking Granary & Rumbu.* Data Appreciation series. https://github.com/oyesina/grain-storage-ng

**Author:** Oyesina Oyerinde · [Medium](https://medium.com/@oyesinaoyerinde)
