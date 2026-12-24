# Patina

**Is platinum following gold east?** An atlas of platinum flows from the mines of South Africa and Russia, through Switzerland, to Asia — built entirely on official monthly customs data.

[![Checks](https://github.com/c-klara/patina/actions/workflows/ci.yml/badge.svg)](https://github.com/c-klara/patina/actions/workflows/ci.yml)
[![Site](https://github.com/c-klara/patina/actions/workflows/pages.yml/badge.svg)](https://c-klara.github.io/patina/)
[![Licence: MIT and CC BY 4.0](https://img.shields.io/badge/licence-MIT%20%C2%B7%20CC%20BY%204.0-lightgrey)](LICENSE)

**[Open the atlas → c-klara.github.io/patina](https://c-klara.github.io/patina/)**

![The map](docs/map.png)

## The question

Gold's centre of gravity moved east over the past decade, and Switzerland's refineries sat in the middle of that move. Patina asks whether platinum is following, and whether it still needs Switzerland to get there. It tracks two kinds of corridor side by side: metal routed **through** Switzerland, and metal shipped **directly** to China, bypassing it altogether.

## What is on the site

| Page | Contents |
|---|---|
| Map | Every corridor, month by month, as ribbons sized by mass; mines, refiners, exchanges, vaults and trading houses as you zoom; a dense corridor monitor |
| Countries | Profile of each trading partner |
| Analysis | Asia share against gold · flow diagram · mirror check (Swiss against Chinese statistics) · supply concentration (HHI) · seasonality · any two periods compared |
| Events | Policy and sanctions watch; events set against the flows they might affect |
| Data | Every series as CSV, a citation, and exports: LinkedIn and Story images, a 20-second video, a one-page PDF brief |

Any view of the map has its own link (`Copy link to this view`), for example `#map?m=2026-09&w=12&u=koz&f=CHN`.

| Overview | Analysis |
|---|---|
| ![Overview](docs/overview.png) | ![Analysis](docs/analysis.png) |

## Method in brief

Platinum is HS 7110.11 and 7110.19; gold, the benchmark, HS 7108.12 and 7108.13. All figures are net mass, so price never appears as volume. Claims rest on 3- or 12-month windows, never single months. Customs data record the country of consignment, not the mine of origin, and Swiss and Chinese statistics will never reconcile exactly; the mirror check shows by how much. Full definitions and limitations are on the site's Methodology page.

## Repository

```
web/        the site: index.html, theme.js (every visual and wording choice), data.js (generated)
src/        pipeline: etl.py (raw files → tidy table), export_web.py (→ web/data.js), metrics.py
data/       raw/ original downloads · processed/ tidy table · events.json (dated, sourced events)
tests/      unit tests for the pipeline and data; e2e_smoke.py runs the site in a browser
tools/      build_media.py regenerates screenshots and the link-preview image
analyst/    a Streamlit working view of the same data
```

## Updating the data

```bash
pip install -r requirements-dev.txt
# 1. put the Swiss-Impex (and optionally China Customs) downloads in data/raw/ and note the query in data/raw/README.md
python -m src.etl --swiss data/raw/swiss_impex.csv --china data/raw/china_customs.csv
python -m src.export_web        # writes web/data.js; the demo banner disappears once real data exist
pytest -q
```

Or commit the raw files and run **Actions → Rebuild data**, which does the same, regenerates the images and opens a pull request for review. Every push is checked (tests, lint, and the site in a real browser) and `main` is published automatically to GitHub Pages.

## Customising

Colours, wording, language, map behaviour and which charts appear are all set in `web/theme.js`; see [CUSTOMIZE.md](CUSTOMIZE.md).

## Citation

Klara Cheng (2026). *Patina: an atlas of platinum flows through Switzerland*, Edition I. https://github.com/c-klara/patina — see [CITATION.cff](CITATION.cff).

Independent research. Not investment advice.
