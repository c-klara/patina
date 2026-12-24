"""Turn raw customs downloads into one tidy table.

Tidy schema (data/processed/flows.csv), one row per month, reporter, flow,
partner and metal:

    month        YYYY-MM
    reporter     CHE (Swiss customs) or CHN (China Customs)
    flow         import | export
    partner      ISO3 code of the partner country
    metal        platinum | palladium | gold
    kg           net mass in kilograms
    value_usd    optional; leave blank if not available
    source       short source label, e.g. "FOCBS Swiss-Impex"

Usage:
    python -m src.etl --swiss data/raw/swiss_impex.csv --china data/raw/china_customs.csv

Raw column names differ by download language and tool version, so the mapping
below is explicit. Before the first run, open your raw file and adjust
SWISS_COLUMNS / CHINA_COLUMNS to its exact headers. The script stops with a
clear message if a column is missing rather than guessing.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

# HS codes (6-digit) -> metal. Unwrought/powder and semi-manufactured forms.
HS_TO_METAL = {
    "711011": "platinum", "711019": "platinum",
    "711021": "palladium", "711029": "palladium",
    "710812": "gold", "710813": "gold",
}

# Edit these to match the exact headers of your Swiss-Impex export.
SWISS_COLUMNS = {
    "month": "Period",          # e.g. 2026-09 or 09.2026
    "flow": "Direction",        # values mapped by FLOW_VALUES
    "partner": "Country ISO3",  # ISO3 partner code; map names in PARTNER_FIX if needed
    "hs": "HS code",
    "kg": "Net mass (kg)",
    "value": None,              # e.g. "Value (CHF)"; None to skip
}

# Edit these to match China Customs (or a Comtrade extract with China as reporter).
CHINA_COLUMNS = {
    "month": "Period",
    "partner": "Partner ISO3",
    "hs": "HS code",
    "kg": "Quantity (kg)",
    "value": None,
}

FLOW_VALUES = {
    "import": "import", "imports": "import", "einfuhr": "import", "importations": "import",
    "export": "export", "exports": "export", "ausfuhr": "export", "exportations": "export",
}

# Fix partner labels that are names rather than ISO3 codes.
PARTNER_FIX = {
    "Hong Kong": "HKG", "China": "CHN", "South Africa": "ZAF", "Russia": "RUS",
    "United States": "USA", "United Kingdom": "GBR", "Germany": "DEU",
}

TIDY_COLUMNS = ["month", "reporter", "flow", "partner", "metal", "kg", "value_usd", "source"]


def _require(df: pd.DataFrame, mapping: dict, label: str) -> None:
    missing = [col for col in mapping.values() if col and col not in df.columns]
    if missing:
        raise SystemExit(
            f"{label}: column(s) {missing} not found.\n"
            f"Headers in file: {list(df.columns)}\n"
            f"Edit the column mapping at the top of src/etl.py."
        )


def _month(series: pd.Series) -> pd.Series:
    """Accept 2026-09, 2026-09-01, 09.2026 and 01.09.2026. ISO dates are read year-first, all others day-first."""
    text = series.astype(str).str.strip()
    text = text.str.replace(r"^(\d{1,2})[./](\d{4})$", lambda m: f"{m.group(2)}-{int(m.group(1)):02d}", regex=True)  # 09.2026
    iso = text.str.match(r"^\d{4}-\d{1,2}(-\d{1,2})?$")
    parsed = pd.Series(pd.NaT, index=text.index, dtype="datetime64[ns]")
    parsed[iso] = pd.to_datetime(text[iso].str.slice(0, 7), errors="coerce", format="%Y-%m")
    parsed[~iso] = pd.to_datetime(text[~iso], errors="coerce", format="mixed", dayfirst=True)
    if parsed.isna().any():
        bad = series[parsed.isna()].unique()[:5]
        raise SystemExit(f"Could not parse these periods: {bad}")
    return parsed.dt.strftime("%Y-%m")


def _hs6(series: pd.Series) -> pd.Series:
    return series.astype(str).str.replace(r"\D", "", regex=True).str[:6]


def load_swiss(path: Path) -> pd.DataFrame:
    raw = pd.read_csv(path)
    _require(raw, SWISS_COLUMNS, "Swiss file")
    c = SWISS_COLUMNS
    out = pd.DataFrame({
        "month": _month(raw[c["month"]]),
        "reporter": "CHE",
        "flow": raw[c["flow"]].astype(str).str.strip().str.lower().map(FLOW_VALUES),
        "partner": raw[c["partner"]].astype(str).str.strip().replace(PARTNER_FIX),
        "metal": _hs6(raw[c["hs"]]).map(HS_TO_METAL),
        "kg": pd.to_numeric(raw[c["kg"]], errors="coerce"),
        "value_usd": pd.NA,
        "source": "FOCBS Swiss-Impex",
    })
    return _finish(out, "Swiss file")


def load_china(path: Path) -> pd.DataFrame:
    raw = pd.read_csv(path)
    _require(raw, CHINA_COLUMNS, "China file")
    c = CHINA_COLUMNS
    out = pd.DataFrame({
        "month": _month(raw[c["month"]]),
        "reporter": "CHN",
        "flow": "import",
        "partner": raw[c["partner"]].astype(str).str.strip().replace(PARTNER_FIX),
        "metal": _hs6(raw[c["hs"]]).map(HS_TO_METAL),
        "kg": pd.to_numeric(raw[c["kg"]], errors="coerce"),
        "value_usd": pd.NA,
        "source": "China Customs",
    })
    return _finish(out, "China file")


def _finish(df: pd.DataFrame, label: str) -> pd.DataFrame:
    dropped = df[df[["flow", "metal", "kg"]].isna().any(axis=1)]
    if len(dropped):
        print(f"{label}: dropped {len(dropped)} rows with unknown flow, HS code or mass.")
    df = df.dropna(subset=["flow", "metal", "kg"])
    return (df.groupby(["month", "reporter", "flow", "partner", "metal", "source"], as_index=False)
              ["kg"].sum()
              .assign(value_usd=pd.NA)[TIDY_COLUMNS])


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--swiss", type=Path, required=True)
    ap.add_argument("--china", type=Path)
    ap.add_argument("--out", type=Path, default=Path("data/processed/flows.csv"))
    args = ap.parse_args()

    frames = [load_swiss(args.swiss)]
    if args.china:
        frames.append(load_china(args.china))
    tidy = pd.concat(frames, ignore_index=True).sort_values(TIDY_COLUMNS[:5])
    args.out.parent.mkdir(parents=True, exist_ok=True)
    tidy.to_csv(args.out, index=False)
    print(f"Wrote {len(tidy):,} rows to {args.out} "
          f"({tidy['month'].min()} to {tidy['month'].max()}).")


if __name__ == "__main__":
    main()
