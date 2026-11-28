# Design

The design system behind **Nigeria's Leaking Granary** and **Rumbu**. It covers who the apps are for, the principles, brand tokens, components, motion and the honesty rules every chart must follow. For how things are built, see [ARCHITECTURE.md](ARCHITECTURE.md).

## Contents

- [Audience](#audience)
- [Design principles](#design-principles)
- [Page shape: Wow → Explore → Trust](#page-shape-wow--explore--trust)
- [Brand tokens](#brand-tokens)
- [Typography](#typography)
- [Layout](#layout)
- [Components](#components)
- [Data visualisation rules](#data-visualisation-rules)
- [Motion](#motion)
- [Writing style](#writing-style)
- [Accessibility checklist](#accessibility-checklist)
- [Release checklist](#release-checklist)

---

## Audience

| Who | Where they come from | What they need |
|---|---|---|
| Everyday Nigerian readers | A Medium article or WhatsApp link, on a phone | Understand one big finding in seconds, without jargon |
| Farmers, traders, cooperative managers | A shared Rumbu link | A quick, trustworthy answer: store or sell? |
| Journalists, researchers, officials | The article, the README | Sources, caveats and downloadable data |

Most visitors use a mid-range Android phone, often on a slow or metered connection.

## Design principles

1. **Surprising in form, boringly honest in substance.** Delight carries the data and never decorates over it.
2. **One true sentence.** Every page makes a single verified finding felt before anything else.
3. **Everyday metaphors.** Sacks, stores, markets and bags, not abstract chart types, wherever possible.
4. **Show the gaps.** Missing or disputed data is shown as missing or disputed. It's often the story.
5. **Phone first, no instructions needed.** If a reader needs a manual, the design is wrong.

## Page shape: Wow → Explore → Trust

| Layer | Purpose | Leaking Granary | Rumbu |
|---|---|---|---|
| **Wow** (first 5 seconds) | Make the finding felt | Splash: the sack drains 4.1 million t | Home hero, plus the sacks in the Store-or-sell result |
| **Explore** | Let the reader take control | Crop, year and view toggles; tap states | Calculator, market and season pickers, silo map |
| **Trust** | Let the page be cited | Caveats, sources, CSV download | About tab, sources, notes under every result |

## Brand tokens

```css
:root {
  --navy:  #14213D;  /* text, headers, primary buttons */
  --blue:  #1F5FAD;  /* data: bars, lines, healthy grain */
  --red:   #C62828;  /* the one thing that matters: losses, warnings, break-even */
  --muted: #4A5672;  /* secondary text (passes 4.5:1 on white) */
  --line:  #E3E7EF;  /* borders, gridlines */
  --soft:  #F4F6FA;  /* card and track backgrounds */
  --bg:    #FFFFFF;  /* page background */
}
```

**Colour rules**
- White background throughout. Navy for structure, blue for data, **red only for loss or risk**. Red must stay rare to keep its meaning.
- The sequential scale for maps runs light blue `#EAF1FB` → blue `#1F5FAD` → navy `#14213D`. Text on tiles switches to white above 45% of the scale.
- Silo status colours, all with white text at AA contrast:

  | Status | Colour |
  |---|---|
  | Working | `#1D6B3A` |
  | Partly working / being built | `#8A5200` |
  | Not working | `#C62828` |
  | Not reported | `#5B667D` |

- Upper-bound or approximate values use a **hatched** fill (`#AFC3E8` / `#D6E0F2` stripes), never a solid one.

## Typography

| Role | Font | Size (phone → desktop) | Weight |
|---|---|---|---|
| Page title | Space Grotesk | 28 → 58 px (`clamp`) | 700 |
| Section heading | Space Grotesk | 22 → 32 px | 700 |
| Big number | Space Grotesk | 30–44 px | 700 |
| Body | Inter | 15–16 px | 400 |
| Labels, notes | Inter | 12–14 px | 500–600 |
| Tile code / value | Inter | 14 / 12 px | 700 / 400 |

- Numbers use `font-variant-numeric: tabular-nums` so columns line up.
- Thousands separators everywhere (`144,064 t`). Tonnes are written as `t`, naira as `₦` before the number.
- The minimum text size is 12 px, and only for secondary notes.

## Layout

- Single column at phone width with a 16 px side gutter. Content maxes out at 960–1080 px.
- Cards have a 16–18 px radius, a 1 px `--line` border and 16 px padding (10 px around the map on phones).
- Two-column layouts (map + panel, silo map + list) collapse to one column below 760–820 px.
- No horizontal scroll at any width. Wide content wraps or scrolls inside its own box.
- Rumbu uses a fixed **bottom navigation** with 4 tabs and 60 px targets, the most reachable spot on a phone.

## Components

| Component | Used in | Rules |
|---|---|---|
| **Segmented control** | Crop / year / view toggles | `aria-pressed`; selected = navy fill, white text; no wrapping inside a button |
| **Tile map** | Both apps | 7-column CSS grid; tiles ≥ 44 px; official two-letter state codes on phones, full names on desktop; selected = inset ring (red in Granary, navy in Rumbu); "schematic, not to scale" note always present |
| **Stat card** | Granary | One big number + one-line meaning + "(estimate)" where modelled |
| **Bar row** | Rankings, crop panel, stages | Label · bar on a soft track · value; bars always start at zero |
| **Capacity track** | Reserve | Dashed outline = full capacity; fill = reported stock; "% full" printed |
| **Sack** | Rumbu result | Blue = kept, red = lost; at most 60 drawn, with a note when scaled |
| **Verdict banner** | Rumbu | Navy when storing pays, red when selling now is better; always followed by the break-even line |
| **Badge** | Silos, samples | White text on status colour; `SAMPLE` badges in navy for anything not real |
| **Note** | Everywhere | 12.5–13 px muted text directly under the thing it qualifies |

## Data visualisation rules

These are non-negotiable.

1. **Never invent or fill a value** to make a visual work. Missing is shown as missing (grey tile, "not reported", "–").
2. **State the unit on screen**: "Each dot = 20,000 tonnes", "per 100 kg bag", "Each full track = 1.3 million t".
3. **Zero-based scales.** Bars start at zero. Percentage maps use 0 → max, so 15% and 17% look similar, because they are.
4. **No implied trends between disagreeing sources.** Snapshots from different sources are separate rows, not a line.
5. **Label modelled numbers as estimates** wherever they appear, and say what kind ("modelled by climate zone").
6. **Show uncertainty**: typical value plus the 6-in-10 range, plus how many seasons it rests on, with a warning below 10.
7. **Match the source's definitions.** For example, APHLIS "post-harvest" includes field losses, so the copy never says "after it left the field".
8. **Sample means SAMPLE.** Anything illustrative carries a visible SAMPLE or EXAMPLE PRICES badge, including share images.

## Motion

- **One scripted moment per app**, about 5 seconds, then the user is in control.
- Easing: cubic in-out for the overall timeline; staggered item delays must finish before progress = 1.
- The Granary splash plays **once per visit**; Replay is always available.
- `prefers-reduced-motion`: skip straight to the end state, with every number shown.
- Animation pauses when off-screen. No looping motion, parallax or confetti.

## Writing style

- Short, plain sentences. Everyday words: *lost*, *store*, *sell*, *bag*, not *post-harvest loss mitigation*.
- Lead with the finding, then the caveat: "Almost every state loses about the same share… APHLIS models loss rates by climate zone."
- Name sources in the interface ("APHLIS estimate", "WFP, 2003–2023").
- Never promise outcomes. Rumbu says "a guide, not financial advice" and "past seasons are not a promise".
- The series line appears on both apps: *"This page is part of a series on Data Appreciation—helping ordinary people understand why data matters in everyday life, public policy, and social development."*

## Accessibility checklist

- [ ] Text contrast at least 4.5:1, including small grey notes
- [ ] Tap targets at least 44 × 44 px
- [ ] Every control is a real `<button>`, `<a>`, `<select>` or `<input>` with a label
- [ ] Every chart has a text equivalent (`aria-label` and/or visible numbers)
- [ ] Colour is never the only signal
- [ ] Keyboard: Tab reaches everything; Escape closes the splash; focus is visible
- [ ] Reduced motion respected

## Release checklist

- [ ] Phone (390 px) and desktop (1280 px) screenshots reviewed
- [ ] No console errors, no horizontal scroll
- [ ] Every on-screen number re-checked against `data/` or the build script
- [ ] Caveats and sources present for every new figure
- [ ] `og.png` updated if the opening view changed
- [ ] README key-findings table still matches the apps
