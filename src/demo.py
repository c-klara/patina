"""Generate a SYNTHETIC demo dataset so the app can be developed before real data arrives.

Every number here is invented. The app shows a red "DEMO DATA" banner whenever
it runs on this file, and it must never be published or screenshotted as real.

    python -m src.demo
"""

from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path("data/demo/flows_demo.csv")
rng = np.random.default_rng(7)
months = pd.period_range("2022-01", "2026-09", freq="M").strftime("%Y-%m")

# (reporter, flow, partner, metal, base monthly kg, trend per year)
ROUTES = [
    # Swiss platinum imports
    ("CHE", "import", "ZAF", "platinum", 2500, 0.00), ("CHE", "import", "GBR", "platinum", 1200, 0.00),
    ("CHE", "import", "USA", "platinum", 500, 0.02), ("CHE", "import", "DEU", "platinum", 420, -0.03),
    ("CHE", "import", "RUS", "platinum", 380, -0.60), ("CHE", "import", "ITA", "platinum", 210, 0.00),
    ("CHE", "import", "BEL", "platinum", 160, 0.00), ("CHE", "import", "JPN", "platinum", 110, 0.00),
    ("CHE", "import", "ZWE", "platinum", 90, 0.04),
    # Swiss platinum exports
    ("CHE", "export", "USA", "platinum", 1300, 0.00), ("CHE", "export", "GBR", "platinum", 1100, -0.02),
    ("CHE", "export", "ITA", "platinum", 900, 0.00), ("CHE", "export", "DEU", "platinum", 600, -0.05),
    ("CHE", "export", "HKG", "platinum", 300, 0.15), ("CHE", "export", "CHN", "platinum", 250, 0.20),
    ("CHE", "export", "JPN", "platinum", 200, 0.00), ("CHE", "export", "IND", "platinum", 120, 0.18),
    ("CHE", "export", "SGP", "platinum", 90, 0.08), ("CHE", "export", "KOR", "platinum", 80, 0.03),
    ("CHE", "export", "TWN", "platinum", 70, 0.02), ("CHE", "export", "THA", "platinum", 50, 0.05),
    ("CHE", "export", "ARE", "platinum", 60, 0.10), ("CHE", "export", "FRA", "platinum", 120, 0.00),
    ("CHE", "export", "BEL", "platinum", 100, 0.00), ("CHE", "export", "NLD", "platinum", 60, 0.00),
    ("CHE", "export", "CAN", "platinum", 50, 0.00), ("CHE", "export", "TUR", "platinum", 40, 0.06),
    # palladium (kept for a later edition)
    ("CHE", "import", "RUS", "palladium", 1500, -0.25), ("CHE", "import", "USA", "palladium", 600, 0.00),
    ("CHE", "export", "DEU", "palladium", 500, -0.05), ("CHE", "export", "USA", "palladium", 450, 0.00),
    ("CHE", "export", "CHN", "palladium", 120, 0.25),
    # gold, the benchmark
    ("CHE", "export", "CHN", "gold", 40000, 0.05), ("CHE", "export", "HKG", "gold", 9000, 0.00),
    ("CHE", "export", "IND", "gold", 25000, 0.00), ("CHE", "export", "GBR", "gold", 30000, -0.05),
    ("CHE", "export", "USA", "gold", 15000, 0.00), ("CHE", "export", "SGP", "gold", 4000, 0.05),
    ("CHE", "export", "THA", "gold", 3000, 0.00), ("CHE", "export", "TUR", "gold", 5000, 0.03),
    ("CHE", "export", "ARE", "gold", 6000, 0.04), ("CHE", "export", "DEU", "gold", 7000, -0.02),
    # China platinum imports
    ("CHN", "import", "ZAF", "platinum", 5500, 0.05), ("CHN", "import", "RUS", "platinum", 1200, 0.05),
    ("CHN", "import", "HKG", "platinum", 700, 0.00), ("CHN", "import", "CHE", "platinum", 250, 0.20),
    ("CHN", "import", "ZWE", "platinum", 300, 0.06), ("CHN", "import", "USA", "platinum", 150, -0.05),
    ("CHN", "import", "GBR", "platinum", 200, 0.00), ("CHN", "import", "DEU", "platinum", 120, 0.00),
    ("CHN", "import", "JPN", "platinum", 100, 0.00),
    ("CHN", "import", "RUS", "palladium", 2500, 0.10), ("CHN", "import", "ZAF", "palladium", 600, 0.00),
]

rows = []
for i, m in enumerate(months):
    years = i / 12
    for reporter, flow, partner, metal, base, trend in ROUTES:
        kg = base * (1 + trend) ** years * rng.lognormal(0, 0.25)
        rows.append((m, reporter, flow, partner, metal, round(kg), "", "SYNTHETIC DEMO"))

df = pd.DataFrame(rows, columns=["month", "reporter", "flow", "partner", "metal", "kg", "value_usd", "source"])
OUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT, index=False)
print(f"Wrote {len(df):,} synthetic rows to {OUT}")
