"""The calculations behind the indicators."""

import math

import pandas as pd
import pytest

from src import metrics


def frame(rows):
    return pd.DataFrame(rows, columns=["month", "reporter", "flow", "partner", "metal", "kg"])


@pytest.fixture
def flows():
    rows = []
    for m in pd.period_range("2025-01", "2025-12", freq="M").strftime("%Y-%m"):
        rows += [
            (m, "CHE", "export", "CHN", "platinum", 30),
            (m, "CHE", "export", "HKG", "platinum", 10),
            (m, "CHE", "export", "USA", "platinum", 60),
            (m, "CHE", "import", "ZAF", "platinum", 80),
            (m, "CHN", "import", "ZAF", "platinum", 300),
            (m, "CHN", "import", "CHE", "platinum", 25),
            (m, "CHN", "import", "HKG", "platinum", 50),
        ]
    return frame(rows)


def test_window_is_inclusive_and_trailing(flows):
    w = metrics.window(flows, "2025-12", 3)
    assert sorted(w["month"].unique()) == ["2025-10", "2025-11", "2025-12"]


def test_asia_share(flows):
    s = metrics.asia_share(flows, "platinum", roll=12)
    assert len(s) == 1
    assert s.iloc[-1] == pytest.approx(0.40)  # (30 + 10) / 100


def test_greater_china_merge_drops_hong_kong_reimports(flows):
    merged = metrics.merge_greater_china(flows, on=True)
    assert not ((merged["reporter"] == "CHN") & (merged["partner"] == "HKG")).any()
    assert merged[(merged["reporter"] == "CHE") & (merged["partner"] == "CHN")]["kg"].sum() == 12 * 40


def test_kpis(flows):
    k = metrics.kpis(flows, "platinum")
    assert k["exports_greater_china"] == 12 * 40
    assert k["share_east"] == pytest.approx(0.40)
    assert k["imports_zaf"] == 12 * 80
    assert k["china_via_swiss_share"] == pytest.approx(25 / 325)


def test_arcs_separate_the_two_route_types(flows):
    a = metrics.arcs(flows, "platinum")
    assert set(a["route"]) == {"via Switzerland", "direct to China"}
    assert not ((a["origin"] == "CHE") & (a["dest"] == "CHN") & (a["route"] == "direct to China")).any()


def test_empty_window_gives_nan_not_error():
    k = metrics.kpis(frame([]), "platinum")
    assert math.isnan(k["share_east"])
