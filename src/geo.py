"""Country reference data: display names, map coordinates and regions.

Coordinates are approximate trade-hub locations (not geometric centroids),
chosen so that arcs land on recognisable places: Zurich for Switzerland,
Rustenburg for South Africa's platinum belt, and so on.
"""

COUNTRIES = {
    # iso3: (name, lon, lat, region)
    "CHE": ("Switzerland", 8.54, 47.37, "Europe"),
    "ZAF": ("South Africa", 27.24, -25.67, "Africa"),
    "ZWE": ("Zimbabwe", 30.05, -17.83, "Africa"),
    "RUS": ("Russia", 37.62, 55.75, "Russia"),
    "CHN": ("China", 121.47, 31.23, "Asia"),
    "HKG": ("Hong Kong", 114.17, 22.32, "Asia"),
    "JPN": ("Japan", 139.69, 35.69, "Asia"),
    "IND": ("India", 72.88, 19.08, "Asia"),
    "SGP": ("Singapore", 103.82, 1.35, "Asia"),
    "KOR": ("South Korea", 126.98, 37.57, "Asia"),
    "TWN": ("Taiwan", 121.56, 25.03, "Asia"),
    "THA": ("Thailand", 100.50, 13.76, "Asia"),
    "ARE": ("United Arab Emirates", 55.27, 25.20, "Middle East"),
    "TUR": ("Turkey", 28.98, 41.01, "Middle East"),
    "USA": ("United States", -74.01, 40.71, "Americas"),
    "CAN": ("Canada", -79.38, 43.65, "Americas"),
    "GBR": ("United Kingdom", -0.13, 51.51, "Europe"),
    "DEU": ("Germany", 8.68, 50.11, "Europe"),
    "ITA": ("Italy", 9.19, 45.46, "Europe"),
    "BEL": ("Belgium", 4.40, 51.22, "Europe"),
    "FRA": ("France", 2.35, 48.86, "Europe"),
    "NLD": ("Netherlands", 4.90, 52.37, "Europe"),
}

ASIA = {iso for iso, v in COUNTRIES.items() if v[3] == "Asia"}
GREATER_CHINA = {"CHN", "HKG"}


def name(iso3: str) -> str:
    return COUNTRIES.get(iso3, (iso3,))[0]


def coords(iso3: str):
    v = COUNTRIES.get(iso3)
    return (v[1], v[2]) if v else None
