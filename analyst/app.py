"""Patina analyst view (Streamlit). The public site is web/index.html; this is a quick working view of the same data.

    streamlit run analyst/app.py      # from the repository root
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd
import plotly.graph_objects as go
import pydeck as pdk
import streamlit as st

from src import geo, metrics

st.set_page_config(page_title="Patina · analyst view", page_icon="◇", layout="wide")

REAL = Path("data/processed/flows.csv")
DEMO = Path("data/demo/flows_demo.csv")

METAL_RGB = {"platinum": (226, 232, 240), "palladium": (214, 172, 94)}
DIRECT_RGB = (94, 196, 182)
SWISS_RGB = (230, 57, 70)

st.markdown(
    """
    <style>
      html, body, [class*="css"] { font-family: 'Inter', 'Helvetica Neue', sans-serif; }
      .kpi { font-family: 'JetBrains Mono', 'SFMono-Regular', Menlo, monospace; font-size: 1.7rem; color: #E2E8F0; }
      .kpi-label { font-size: 0.72rem; letter-spacing: 0.08em; text-transform: uppercase; color: #8B95A7; }
      .source { font-size: 0.72rem; color: #6B7485; }
      .demo { background: #7F1D1D; color: #FEE2E2; padding: 0.5rem 0.9rem; border-radius: 4px; font-size: 0.85rem; }
      .block-container { padding-top: 2rem; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load() -> tuple[pd.DataFrame, bool]:
    if REAL.exists():
        return pd.read_csv(REAL, dtype={"month": str}), False
    return pd.read_csv(DEMO, dtype={"month": str}), True


df, is_demo = load()
months = sorted(df["month"].unique())

# ---------- Header ----------
st.markdown("##### CORRIDORS · EDITION 1")
st.title("Is platinum following gold east?")
st.caption("How platinum and palladium move between South Africa, Russia, Switzerland and China. "
           "Monthly customs data, with a lag of one to two months.")
if is_demo:
    st.markdown('<div class="demo"><b>DEMO DATA.</b> All figures on this page are synthetic and for development only. '
                'Do not publish or screenshot.</div>', unsafe_allow_html=True)

# ---------- Controls ----------
c1, c2, c3, c4 = st.columns([1.7, 3, 1.1, 1.2])
metal = c1.segmented_control("Metal", ["platinum", "palladium"], default="platinum", format_func=str.title) or "platinum"
end_month = c2.select_slider("Window ending", options=months, value=months[-1])
span = c3.segmented_control("Window", [3, 12], default=12, format_func=lambda m: f"{m}M") or 12
gc = c4.toggle("Greater China", value=True, help="Combine mainland China and Hong Kong, which acts largely as a transit point.")

data = metrics.merge_greater_china(df, gc)
win = metrics.window(data, end_month, span)

# ---------- Flow map ----------
a = metrics.arcs(win, metal)
a = a[a["origin"].map(geo.coords).notna() & a["dest"].map(geo.coords).notna()].copy()
if a.empty:
    st.warning("No flows for this selection.")
    st.stop()

a["src"] = a["origin"].map(geo.coords).map(list)
a["dst"] = a["dest"].map(geo.coords).map(list)
max_kg = a["kg"].max()
a["width"] = 1.5 + 14 * (a["kg"] / max_kg) ** 0.6
base = METAL_RGB[metal]
a["src_rgb"] = a["route"].map(lambda r: [*base, 70] if r == "via Switzerland" else [*DIRECT_RGB, 50])
a["dst_rgb"] = a["route"].map(lambda r: [*base, 235] if r == "via Switzerland" else [*DIRECT_RGB, 210])
a["label"] = a.apply(lambda r: f"{geo.name(r['origin'])} → {geo.name(r['dest'])}", axis=1)
a["kg_fmt"] = a["kg"].map(lambda v: f"{v:,.0f} kg")

nodes = pd.DataFrame(
    [{"iso": iso, "name": geo.name(iso), "lon": geo.coords(iso)[0], "lat": geo.coords(iso)[1]}
     for iso in set(a["origin"]) | set(a["dest"])]
)
nodes["rgb"] = nodes["iso"].map(lambda i: [*SWISS_RGB, 255] if i == "CHE" else [200, 205, 215, 200])
nodes["radius"] = nodes["iso"].map(lambda i: 7 if i == "CHE" else 4)

deck = pdk.Deck(
    layers=[
        pdk.Layer("ArcLayer", a, get_source_position="src", get_target_position="dst",
                  get_source_color="src_rgb", get_target_color="dst_rgb", get_width="width",
                  get_height=0.45, great_circle=True, pickable=True, auto_highlight=True),
        pdk.Layer("ScatterplotLayer", nodes, get_position="[lon, lat]", get_fill_color="rgb",
                  get_radius="radius", radius_units="pixels", pickable=False),
        pdk.Layer("TextLayer", nodes, get_position="[lon, lat]", get_text="name", get_size=12,
                  get_color=[170, 178, 192], get_pixel_offset=[0, -14], font_family="Helvetica, Arial, sans-serif", character_set="auto"),
    ],
    initial_view_state=pdk.ViewState(latitude=22, longitude=30, zoom=1.05, pitch=28, bearing=0),
    map_style=pdk.map_styles.CARTO_DARK,
    tooltip={"html": "<b>{label}</b><br/>{kg_fmt}<br/><span style='color:#8B95A7'>{route}</span>",
             "style": {"backgroundColor": "#0F141C", "color": "#E2E8F0", "fontSize": "12px"}},
)

left, right = st.columns([3.2, 1])
with left:
    st.pydeck_chart(deck, height=560)
    st.markdown(
        f'<span class="source">Arc width ∝ kilograms over the {span}-month window ending {end_month}. '
        f'Light arcs: flows via Switzerland (Swiss customs). Teal arcs: direct imports into China (China Customs). '
        f'Sources: {", ".join(sorted(df["source"].unique()))}.</span>',
        unsafe_allow_html=True,
    )

k = metrics.kpis(win, metal)
with right:
    def kpi(label, value):
        st.markdown(f'<div class="kpi-label">{label}</div><div class="kpi">{value}</div><br/>', unsafe_allow_html=True)

    kpi("Swiss exports to Greater China", f"{k['exports_greater_china']:,.0f} kg")
    kpi("Share of Swiss exports going to Asia", f"{k['share_east']:.0%}")
    kpi("Swiss imports from South Africa", f"{k['imports_zaf']:,.0f} kg")
    kpi("China's imports arriving via Switzerland", f"{k['china_via_swiss_share']:.0%}")

# ---------- The guiding question ----------
st.divider()
st.subheader("Platinum versus gold: share of Swiss exports going to Asia")
st.caption("12-month rolling share by mass. If platinum is following gold east, the two lines converge.")

fig = go.Figure()
for m, colour in [("gold", "#D4A017"), (metal, f"rgb{METAL_RGB[metal]}")]:
    s = metrics.asia_share(df, m)
    fig.add_scatter(x=s.index, y=s.values, mode="lines", name=m.title(),
                    line=dict(width=2.2, color=colour))
fig.update_layout(
    template="plotly_dark", height=340, margin=dict(l=10, r=10, t=10, b=10),
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    yaxis=dict(tickformat=".0%", gridcolor="#1F2733", range=[0, 1]),
    xaxis=dict(gridcolor="#1F2733"), legend=dict(orientation="h", y=1.1),
    font=dict(family="Inter, sans-serif", color="#AAB2C0"),
)
st.plotly_chart(fig, width="stretch")

st.markdown(
    f'<span class="source">Data last updated: {months[-1]}. Independent research by Klara Cheng; '
    f'not investment advice. See Methodology for definitions and limitations.</span>',
    unsafe_allow_html=True,
)
