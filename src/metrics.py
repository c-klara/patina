"""Calculations behind the map and the indicators. Kept separate from the app so they can be tested."""

from __future__ import annotations

import pandas as pd

from .geo import ASIA, GREATER_CHINA


def window(df: pd.DataFrame, end_month: str, months: int) -> pd.DataFrame:
    """Rows in the trailing window of `months` ending at `end_month` (inclusive)."""
    end = pd.Period(end_month, freq="M")
    start = end - (months - 1)
    p = pd.PeriodIndex(df["month"], freq="M")
    return df[(p >= start) & (p <= end)]


def merge_greater_china(df: pd.DataFrame, on: bool) -> pd.DataFrame:
    """Optionally fold Hong Kong into mainland China, and drop CHN<-HKG re-imports to avoid double counting."""
    if not on:
        return df
    out = df.copy()
    out = out[~((out["reporter"] == "CHN") & (out["partner"] == "HKG"))]
    out.loc[out["partner"].isin(GREATER_CHINA), "partner"] = "CHN"
    return out


def arcs(df: pd.DataFrame, metal: str) -> pd.DataFrame:
    """Aggregate a window into arcs: origin, destination, kg, route type."""
    d = df[df["metal"] == metal]
    swiss = d[d["reporter"] == "CHE"].copy()
    swiss["origin"] = swiss.apply(lambda r: r["partner"] if r["flow"] == "import" else "CHE", axis=1)
    swiss["dest"] = swiss.apply(lambda r: "CHE" if r["flow"] == "import" else r["partner"], axis=1)
    swiss["route"] = "via Switzerland"

    china = d[(d["reporter"] == "CHN") & (d["partner"] != "CHE")].copy()
    china["origin"], china["dest"], china["route"] = china["partner"], "CHN", "direct to China"

    both = pd.concat([swiss, china])
    return both.groupby(["origin", "dest", "route"], as_index=False)["kg"].sum()


def asia_share(df: pd.DataFrame, metal: str, roll: int = 12) -> pd.Series:
    """Rolling share of Swiss exports (by kg) going to Asia, by month."""
    d = df[(df["reporter"] == "CHE") & (df["flow"] == "export") & (df["metal"] == metal)]
    monthly = d.pivot_table(index="month", columns=d["partner"].isin(ASIA), values="kg",
                            aggfunc="sum", fill_value=0)
    monthly = monthly.reindex(columns=[False, True], fill_value=0).sort_index()
    rolled = monthly.rolling(roll, min_periods=roll).sum()
    return (rolled[True] / rolled.sum(axis=1)).dropna()


def kpis(win: pd.DataFrame, metal: str) -> dict:
    d = win[win["metal"] == metal]
    ch_exp = d[(d["reporter"] == "CHE") & (d["flow"] == "export")]
    ch_imp = d[(d["reporter"] == "CHE") & (d["flow"] == "import")]
    cn_imp = d[(d["reporter"] == "CHN") & (d["partner"] != "HKG")]
    to_gc = ch_exp[ch_exp["partner"].isin(GREATER_CHINA)]["kg"].sum()
    via_ch = cn_imp[cn_imp["partner"] == "CHE"]["kg"].sum()
    return {
        "exports_total": ch_exp["kg"].sum(),
        "exports_greater_china": to_gc,
        "share_east": (ch_exp[ch_exp["partner"].isin(ASIA)]["kg"].sum() / ch_exp["kg"].sum()) if len(ch_exp) else float("nan"),
        "imports_zaf": ch_imp[ch_imp["partner"] == "ZAF"]["kg"].sum(),
        "china_via_swiss_share": (via_ch / cn_imp["kg"].sum()) if cn_imp["kg"].sum() else float("nan"),
    }
