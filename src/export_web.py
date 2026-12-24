"""Export the tidy flow table to web/data.js for the atlas page.

    python -m src.export_web

Writes raw monthly series (one array of kilograms per reporter, flow, partner
and metal, aligned to a common month axis). All windows, shares and mirror
comparisons are computed in the browser, so the page stays transparent and
every figure can be traced back to these series.

Uses data/processed/flows.csv when it exists, otherwise the synthetic demo
file; the page then shows a DEMO DATA banner.
"""

import json
from pathlib import Path

import pandas as pd

from . import geo

REAL = Path("data/processed/flows.csv")
DEMO = Path("data/demo/flows_demo.csv")
EVENTS = Path("data/events.json")
OUT = Path("web/data.js")


def main() -> None:
    is_demo = not REAL.exists()
    df = pd.read_csv(DEMO if is_demo else REAL, dtype={"month": str})
    months = sorted(df["month"].unique())
    idx = {m: i for i, m in enumerate(months)}

    series = {}
    for (rep, flow, partner, metal), grp in df.groupby(["reporter", "flow", "partner", "metal"]):
        arr = [0] * len(months)
        for m, kg in zip(grp["month"], grp["kg"], strict=True):
            arr[idx[m]] += float(kg)
        series[f"{rep}|{flow}|{partner}|{metal}"] = [round(v) for v in arr]

    payload = {
        "demo": is_demo,
        "updated": months[-1],
        "months": months,
        "sources": sorted(df["source"].unique()),
        "places": {iso: {"name": v[0], "lon": v[1], "lat": v[2], "region": v[3]} for iso, v in geo.COUNTRIES.items()},
        "series": series,
        "events": json.loads(EVENTS.read_text()) if EVENTS.exists() else [],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("window.CORRIDORS_DATA = " + json.dumps(payload, separators=(",", ":")) + ";\n")
    print(f"Wrote {OUT} ({OUT.stat().st_size / 1024:.0f} KB, {len(series)} series, "
          f"{months[0]} to {months[-1]}, demo={is_demo})")


if __name__ == "__main__":
    main()
