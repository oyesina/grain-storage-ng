# Nigeria grain storage: dataset for the interactive

Compiled 27 November 2026 for the Data Appreciation grain-storage visual. Every figure comes from a source retrieved on that date.

## Files

| File | Rows | What it holds |
|---|---|---|
| `aphlis_state_postharvest_losses.csv` | 296 | Post-harvest loss by **state × crop × year**: 36 states + FCT, 4 crops (maize, rice, sorghum, millet), 2020 and 2022 |
| `grain_reserve_stock.csv` | 8 | Strategic grain reserve stock levels, 2009–2023, with the capacity each source quotes |
| `grain_reserve_silos.csv` | 29 | Named federal silos: town, state, management and status |
| `national_context.csv` | 19 | National headline figures: APHLIS totals and stage losses, Cadre Harmonisé hunger, official loss statements |

### `aphlis_state_postharvest_losses.csv` columns
`year`, `state`, `zone` (geopolitical zone), `crop`, `loss_pct`, `loss_tonnes`, `implied_production_tonnes`

- `loss_pct` and `loss_tonnes` come straight from the APHLIS CSV downloads (dry-weight losses).
- `implied_production_tonnes` = loss_tonnes ÷ loss_pct × 100. **We derived it.** APHLIS doesn't publish it per state. Check: the 2020 state rows add up to APHLIS's published national totals for all four crops (maize 2,174,861 t lost of 12,403,300 t).
- A blank or zero means APHLIS records no production of that crop in that state.

## Caveats to show in the visual

1. **APHLIS numbers are modelled estimates, not field measurements.** They combine loss profiles from peer-reviewed studies with local information on weather, pests and storage time. Many states share the same loss %, because states in the same climate zone get the same profile. The differences between states come mostly from how much they produce.
2. **The 2022 maize production looks suspect.** It implies 7,886,242 t, almost exactly the 7,886,259 t that APHLIS shows for 2013 and 2016–2018. That looks like a repeated placeholder. Use 2020 as the headline year and label 2022 with care.
3. **The reserve stock figures come from news reports and don't fully agree.** Daily Trust gives 219,900 t at end-2022. ThisDay, citing a 2023 FMARD/AGRA report, gives 100,000 t in May 2022. The mid-2023 figure is "below 150,000 t", from unnamed sources. Quoted capacity also varies: 1.0m t (about 2017), 1.3m t (2023) and 1,336,000 t (2019 and 2024).
4. **The silo list is incomplete.** Sources say there are 33 silos, but only 29 are named. Gusau (100,000 t) is the only silo with a published capacity. Where the source gave only the town, the state is our assignment (marked in `note`).
5. **No state-level Cadre Harmonisé data.** Only national totals were available, so a hunger map overlay can't be built yet. It would need the CH state fiches (or the HDX dataset).

## Sources
- APHLIS dry-weight loss tables (CSV downloads): https://www.aphlis.net/en/data/tables/dry-weight-losses/NG/all-crops/2020?metric=tns (also `metric=prc`, and the same for 2022)
- APHLIS overviews: https://www.aphlis.net/en/data/tables/overview/NG/maize/2020 · https://aphlis.net/en/data/tables/overview/NG/all-crops/2020
- Daily Trust, 24 Jul 2023: https://dailytrust.com/amid-shrinking-reserves-concerns-mount-over-tinubus-directives-on-grains/
- ThisDay, 8 Mar 2024: https://thisdaylive.com/index.php/2024/03/08/state-of-nigerias-food-reserves
- DAI working paper for the EC, Mar 2019: https://capacity4dev.europa.eu/media/90210/download/b735441f-e655-4845-9754-389fd7006afd_en
- Nigerian Tribune (undated): https://tribuneonlineng.com/empty-silos-nigerias-total-grains-reserve-will-consumed-two-weeks-experts-says/amp/
- PRNigeria, 3 Feb 2020: https://prnigeria.com/2020/02/03/grains-reserve-deplet-food-shortage-says-minister
- Nairametrics, 8 Feb 2024 and 23 Apr 2026
- Cadre Harmonisé fiche, 2 Jul 2026: https://agrhymet.cilss.int/wp-content/uploads/2026/07/CH-FICHE-COMMUNICATION-JUIN-2026_english.pdf
