# Architecture

This document explains how the two apps in this repository are built: **Nigeria's Leaking Granary** (`/index.html`) and **Rumbu** (`/rumbu/index.html`). For visual and interaction rules, see [DESIGN.md](DESIGN.md).

## Contents

- [Principles](#principles)
- [System overview](#system-overview)
- [Data pipeline](#data-pipeline)
- [Leaking Granary](#leaking-granary)
- [Rumbu](#rumbu)
  - [Routing](#routing)
  - [Store-or-sell calculation](#store-or-sell-calculation)
  - [Rumbu past-seasons method](#rumbu-past-seasons-method)
  - [Public silos](#public-silos)
- [State and persistence](#state-and-persistence)
- [Performance](#performance)
- [Accessibility](#accessibility)
- [Testing](#testing)
- [Deployment](#deployment)
- [Planned architecture: Phases 2 and 3](#planned-architecture-phases-2-and-3)

---

## Principles

1. **Static and self-contained.** Each app is one HTML file with inline CSS, JavaScript and data. There's no framework, bundler or server, so anyone can edit it on github.com and GitHub Pages serves it as-is.
2. **Data embedded, also published.** The data an app needs is embedded as JavaScript constants for instant load on slow connections. The same data is published as CSV in `data/` for reuse and checking.
3. **Every number is traceable.** Each figure on screen comes from a source listed in `data/README.md`, or is calculated from one by a method documented here.
4. **Phone first.** Built and tested at 390 px wide first, then at desktop width.
5. **Nothing leaves the device.** No backend, no analytics, no personal data.

## System overview

```mermaid
flowchart LR
  subgraph Sources["Public sources"]
    A[APHLIS loss tables<br/>2020, 2022]
    W[WFP food prices<br/>HDX CSV]
    N[News & reports<br/>Daily Trust, ThisDay,<br/>DAI/EC, Tribune]
    C[Cadre Harmonisé]
  end
  subgraph Build["Offline preparation"]
    D[data/*.csv<br/>cleaned tables]
    S[scripts/build_rumbu_price_changes.py<br/>→ season.json]
  end
  subgraph Site["GitHub Pages (static)"]
    G[index.html<br/>Leaking Granary]
    R[rumbu/index.html<br/>Rumbu]
    DL[data/ download page]
  end
  A --> D
  N --> D
  C --> D
  W --> S
  D -->|embedded as JS constants| G
  D -->|rates, silos, stock| R
  S -->|SEASON constant| R
  D --> DL
  User((Phone browser)) --> G
  User --> R
  R -. form entries .-> LS[(localStorage<br/>on device)]
  G -. intro seen .-> SS[(sessionStorage<br/>on device)]
```

## Data pipeline

| Output | Built from | How |
|---|---|---|
| `data/aphlis_state_postharvest_losses.csv` | APHLIS dry-weight loss downloads (tonnes and %, all crops, 2020 and 2022) | One row per year × state × crop. `implied_production_tonnes = loss_tonnes ÷ loss_pct × 100`. Checked: 2020 state rows add up to APHLIS national totals. |
| `data/grain_reserve_stock.csv` | Daily Trust, ThisDay, DAI/EC paper, Nigerian Tribune, Nairametrics | One row per published stock figure, with source, URL and a note on conflicts. |
| `data/grain_reserve_silos.csv` | Daily Trust (2023), ThisDay (2024), PRNigeria (2020) | One row per named silo. The state is added by us where the source gave only the town (marked in `note`). |
| `data/national_context.csv` | APHLIS overviews, Cadre Harmonisé, Nairametrics, NAN | Headline national figures. |
| `SEASON` constant in `rumbu/index.html` | `wfp_food_prices_nga.csv` (HDX) | `scripts/build_rumbu_price_changes.py`, see [method](#rumbu-past-seasons-method). |

Embedded constants:

| Constant | App | Contents |
|---|---|---|
| `LOSSES` | Granary | Rows of `{year, state, zone, crop, loss_pct, loss_tonnes}` |
| `STOCK`, `STOCK_META` | Both | Reserve stock snapshots and their source labels |
| `SILOS` | Both | `{town, state, capacity, status, mgmt}` |
| `RATES` | Rumbu | APHLIS 2020 total post-harvest loss % by state × crop |
| `STORAGE` | Rumbu | APHLIS 2020 national household-storage loss %: maize 4.7, rice 0.9, sorghum 2.6, millet 0.9 |
| `SEASON` | Rumbu | Price-change deciles by crop × market × start month × months stored |
| `POS` | Both | Schematic tile-grid positions for 36 states + FCT |

## Leaking Granary

Single page, top to bottom:

| Component | Implementation |
|---|---|
| Splash: draining sack | Full-screen fixed overlay with a `<canvas>`. 1,454 dots (1 dot = 20,000 t) fill a sack path. The dot size is found by searching down from large until all dots fit. 206 red dots fall through the sack's bottom into a pile. One 5-second eased timeline; each red dot has a staggered delay, ending by progress = 1. |
| Tile map | CSS grid of `<button>` elements (7 columns, positions from `POS`). Colour comes from value ÷ max. *Share lost* uses a 0-based scale so similar rates look similar. |
| State panel | Recomputed from `LOSSES` on each selection. |
| Top 10 | Sorted from the same values as the map. |
| Maize stages | Static APHLIS 2020 stage percentages. |
| Reserve rows | One row per stock snapshot, each bar measured against the 1.3 million t capacity. No time axis, to avoid suggesting a trend between sources that disagree. |
| Silo list | Filter chips by status category. |

## Rumbu

### Routing

Hash-based views: `#home`, `#decide`, `#silos`, `#store`, `#about`. A `hashchange` listener toggles one `<section class="view">` at a time and sets `aria-current` on the bottom navigation. There's no history library. Deep links like `/rumbu/#silos` work and can be shared.

### Store-or-sell calculation

Inputs: `bags` (100 kg), `now` (₦ per bag today), `later` (₦ per bag expected), `cost` (₦ total storage costs), `loss` (% of grain lost in storage; default `STORAGE[crop]`).

```
kept       = bags × (1 − loss/100)
sell_now   = bags × now
store      = kept × later − cost
difference = store − sell_now
break_even = (sell_now + cost) ÷ kept        # price per bag at which storing equals selling now
need_rise  = break_even ÷ now − 1            # as a %
```

Up to 60 sacks are drawn per option; the last `round(shown × loss)` sacks in the storage column are red.

### Rumbu past-seasons method

Built by `scripts/build_rumbu_price_changes.py` from WFP wholesale prices per 100 kg (white maize, white sorghum, millet, local rice):

1. Average to one price per crop × market × month.
2. For each market and each season, with start month *s* ∈ {Sep, Oct, Nov, Dec} and storage length *k* ∈ 1–9 months:
   `change = price(s + k) ÷ price(s) − 1`, always within the same market.
3. Keep combinations with **≥ 3 market-seasons**. Store the deciles (0, 10, …, 100th percentile) and `n`.
4. Compute the same for all markets pooled (`"All"`).

In the app:
- **Typical change** = the 50th percentile. **"6 out of 10 seasons"** = the 20th to 80th percentile.
- **Share of seasons beating break-even** = linear interpolation of `need_rise` within the deciles.
- If the chosen market has no data for the combination, Rumbu falls back to `"All"` and says so. Fewer than 10 market-seasons triggers a "rough guide" warning.
- Prices are nominal naira, so past inflation is included, and the app says this.

### Public silos

`SILOS` rows are grouped by state. Each silo's `status` text is classified as *Working*, *Partly working*, *Being built*, *Not working* or *Not reported*. A state's colour is its best-performing silo's category (Working, then Partly/Being built, then Not working, then Not reported). States without a named silo are greyed out and can't be tapped.

## State and persistence

| What | Where | Why |
|---|---|---|
| Granary: intro already seen | `sessionStorage['granary-intro']` | Splash plays once per visit, not on every reload |
| Rumbu: form entries | `localStorage['rumbu.*']` | Convenience for returning users, on their own device only |

All storage access is wrapped in `try/catch`, so private browsing and blocked storage don't break the apps.

## Performance

- No external JavaScript. Google Fonts is the only third-party request, and system fonts take over if it fails.
- Leaking Granary is about 70 KB of HTML; Rumbu is about 170 KB, mostly the embedded price table.
- The canvas animation draws about 1,450 dots per frame, uses at most 2× pixel ratio, and pauses when off-screen (IntersectionObserver).
- `prefers-reduced-motion` shows the end state with no animation.

## Accessibility

- Real `<button>` and `<a>` elements for every control; tap targets are at least 44 px.
- Every chart has a text equivalent (an `aria-label` summary, visible numbers, or both).
- Colour is never the only signal: values are printed on tiles and bars, and statuses are written out.
- The splash is a `role="dialog"` with Skip and Escape to close; focus moves to the continue button when it appears.
- Text is at least 12 px on phone, with body text 14–16 px.

## Testing

Headless Chromium (Playwright) runs before each release:

- Screenshots at 390 × 844 and 1280 × 900, checked by eye.
- No console or page errors; no horizontal overflow (`scrollWidth ≤ viewport`).
- Interaction checks: splash continue/skip/Escape/replay; once-per-session splash; crop, year and view switches; tile tap; Rumbu routing; calculator outputs.
- Number checks: headline figures recomputed from the CSVs; Rumbu's embedded `SEASON` must equal the script's output exactly.

## Deployment

GitHub Pages, `main` branch, root folder. No CI is required. To release, commit changed files to `main`. The share previews use absolute `og:image` URLs, so `og.png` and `rumbu/og.png` must stay at those paths.

## Planned architecture: Phases 2 and 3

> **Not built yet.** Everything in this section is a plan.

```mermaid
flowchart LR
  F[Store manager<br/>WhatsApp / USSD] -->|weekly check-in| API[Small backend<br/>check-in API]
  SN[Low-cost sensor<br/>heat, damp, CO₂] -->|hourly| API
  API --> DB[(Store records)]
  DB --> AL[Alert service<br/>SMS / voice: Hausa, Yoruba, Igbo, English]
  DB --> AG[Anonymous aggregation<br/>by state & crop]
  AG -->|public JSON| R[rumbu/index.html]
  DB -->|own store only| R
```

- **Phase 2:** cooperatives answer four questions weekly (bags in store, warm?, weevils?, mould?). Their history replaces the APHLIS default loss rate in *Store or sell* for that store.
- **Phase 3:** sensors in pooled stores feed the same records, with alerts when CO₂ or temperature rise.
- **Public output:** only anonymous, aggregated state × crop figures, published as static JSON, so the public site stays static.
- **Privacy by design:** store-level data stays private to the store. Phone numbers are used only for alerts and are never published.
