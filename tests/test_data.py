"""The published data: events with sources, and a data file the site can trust."""

import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def events():
    return json.loads((ROOT / "data" / "events.json").read_text())


def site_data():
    text = (ROOT / "web" / "data.js").read_text()
    return json.loads(re.match(r"window\.CORRIDORS_DATA = (.*);\s*$", text, re.S).group(1))


def test_every_event_is_dated_sourced_and_classified():
    for e in events():
        date.fromisoformat(e["date"])
        assert e["url"].startswith("https://"), e["title"]
        assert e["source"] and e["title"] and e["detail"]
        assert e["metal"] in {"platinum", "palladium", "gold", "both"}
        for k in ("cat", "jur", "status", "corridor"):
            assert e.get(k), f"{e['title']}: missing {k}"


def test_events_are_in_order():
    d = [e["date"] for e in events()]
    assert d == sorted(d)


def test_series_align_with_the_month_axis():
    D = site_data()
    assert D["months"] == sorted(D["months"])
    for key, arr in D["series"].items():
        rep, flow, partner, metal = key.split("|")
        assert len(arr) == len(D["months"]), key
        assert all(v >= 0 for v in arr), key
        assert rep in {"CHE", "CHN"} and flow in {"import", "export"} and metal in {"platinum", "palladium", "gold"}
        assert partner in D["places"], f"{key}: no coordinates for {partner}"


def test_demo_flag_matches_sources():
    D = site_data()
    assert D["demo"] == ("SYNTHETIC DEMO" in D["sources"])
