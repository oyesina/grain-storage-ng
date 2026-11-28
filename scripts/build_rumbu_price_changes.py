"""Build Rumbu's "What past seasons show" price-change table from WFP market prices.

Input : wfp_food_prices_nga.csv from the Humanitarian Data Exchange
        https://data.humdata.org/dataset/wfp-food-prices-for-nigeria
        (download it in a browser; HDX does not allow automated downloads).
Output: a compact JSON file that is pasted into rumbu/index.html as `const SEASON = ...`.

Method
------
* Keep wholesale prices per 100 kg for white maize, white sorghum, millet and local rice.
* Average to one price per crop, market and month.
* For every market and season, compare the price in the start month (Sep-Dec)
  with the price k months later (k = 1..9) in the SAME market:
      change = price(start + k) / price(start) - 1
* Summarise the changes as deciles (0th, 10th, ..., 100th percentile), for each
  market separately and for all markets pooled ("All").
  A combination is kept only if it has at least 3 market-seasons.
* Prices are nominal naira, so past inflation is included.

Usage
-----
    python scripts/build_rumbu_price_changes.py wfp_food_prices_nga.csv season.json
"""
import json
import sys

import numpy as np
import pandas as pd

CROPS = {
    "Maize (white)": "Maize",
    "Sorghum (white)": "Sorghum",
    "Millet": "Millet",
    "Rice (local)": "Rice",
}
START_MONTHS = [9, 10, 11, 12]   # September to December
MAX_MONTHS = 9                   # store for 1..9 months
MIN_OBS = 3                      # minimum market-seasons per combination


def month_label(ym: int) -> str:
    return pd.Timestamp(year=ym // 12, month=ym % 12 + 1, day=1).strftime("%b %Y")


def build(src: str) -> dict:
    # Row 2 of the HDX file is an HXL hashtag row, not data.
    df = pd.read_csv(src, skiprows=[1], low_memory=False)
    df["date"] = pd.to_datetime(df["date"])
    w = df[(df.unit == "100 KG") & (df.pricetype == "Wholesale") & (df.commodity.isin(CROPS))].copy()
    w["crop"] = w.commodity.map(CROPS)
    w["ym"] = w.date.dt.year * 12 + w.date.dt.month - 1
    w = w.groupby(["crop", "market", "admin1", "ym"], as_index=False).price.mean()

    season, meta = {}, {}
    for crop, g in w.groupby("crop"):
        season[crop] = {}
        for market in ["All"] + sorted(g.market.unique()):
            gg = g if market == "All" else g[g.market == market]
            prices = {(m, ym): p for m, ym, p in zip(gg.market, gg.ym, gg.price)}
            table = {}
            for start in START_MONTHS:
                for k in range(1, MAX_MONTHS + 1):
                    changes = [
                        prices[(m, ym + k)] / p - 1
                        for (m, ym), p in prices.items()
                        if ym % 12 + 1 == start and (m, ym + k) in prices and p > 0
                    ]
                    if len(changes) >= MIN_OBS:
                        pct = np.array(changes) * 100
                        table[f"{start}-{k}"] = {
                            "n": len(changes),
                            "q": [int(round(float(np.percentile(pct, q)))) for q in range(0, 101, 10)],
                        }
            if table:
                season[crop][market] = table
        meta[crop] = {"first": month_label(int(g.ym.min())), "last": month_label(int(g.ym.max()))}

    markets = {m: s for m, s in zip(w.market, w.admin1)}
    return {"season": season, "meta": meta, "markets": markets}


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: build_rumbu_price_changes.py <wfp_food_prices_nga.csv> <out.json>")
    data = build(sys.argv[1])
    with open(sys.argv[2], "w") as f:
        json.dump(data, f, separators=(",", ":"))
    for crop, t in data["season"].items():
        e = t["All"]["11-6"]
        print(f"{crop}: Nov->May typical change {e['q'][5]}% (n={e['n']})")
