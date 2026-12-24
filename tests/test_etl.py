"""Parsing raw customs files into the tidy table."""

import pandas as pd
import pytest

from src import etl


@pytest.mark.parametrize("raw, want", [("2026-09", "2026-09"), ("2026-09-01", "2026-09"), ("01.09.2026", "2026-09")])
def test_month_formats(raw, want):
    assert etl._month(pd.Series([raw])).iloc[0] == want


def test_unparseable_month_stops_with_message():
    with pytest.raises(SystemExit):
        etl._month(pd.Series(["not a month"]))


def test_hs_codes_map_to_metals():
    hs = etl._hs6(pd.Series(["7110.11.00", "711019", "7108 12", "7110.21"]))
    assert list(hs.map(etl.HS_TO_METAL)) == ["platinum", "platinum", "gold", "palladium"]


def test_swiss_file_round_trip(tmp_path):
    c = etl.SWISS_COLUMNS
    raw = pd.DataFrame({c["month"]: ["2026-08", "2026-08", "2026-08"], c["flow"]: ["Ausfuhr", "Einfuhr", "Ausfuhr"],
                        c["partner"]: ["China", "ZAF", "USA"], c["hs"]: ["7110.11", "7110.11", "9999.99"], c["kg"]: [10, 20, 5]})
    p = tmp_path / "swiss.csv"
    raw.to_csv(p, index=False)
    tidy = etl.load_swiss(p)
    assert list(tidy.columns) == etl.TIDY_COLUMNS
    assert len(tidy) == 2  # the unknown HS code is dropped, loudly
    assert set(tidy["partner"]) == {"CHN", "ZAF"}
    assert set(tidy["flow"]) == {"export", "import"}


def test_missing_column_stops_with_message(tmp_path):
    p = tmp_path / "bad.csv"
    pd.DataFrame({"x": [1]}).to_csv(p, index=False)
    with pytest.raises(SystemExit, match="not found"):
        etl.load_swiss(p)


def test_month_and_year_only():
    assert etl._month(pd.Series(["09.2026"])).iloc[0] == "2026-09"
