import streamlit as st

st.set_page_config(page_title="Patina · Methodology", page_icon="◇", layout="centered")

st.title("Methodology")

st.markdown("""
### What is measured

| Metal | HS codes | Forms |
| --- | --- | --- |
| Platinum | 7110.11, 7110.19 | Unwrought or powder; semi-manufactured |
| Palladium | 7110.21, 7110.29 | Unwrought or powder; semi-manufactured |
| Gold (comparison) | 7108.12, 7108.13 | Non-monetary, unwrought; semi-manufactured |

All flows are measured by **net mass in kilograms**, so that price movements do not appear as changes in volume.

### Sources

- **Swiss flows:** Federal Office for Customs and Border Security (FOCBS), Swiss-Impex, monthly trade by partner country.
- **China's imports:** General Administration of Customs of China, monthly imports by country of origin.

### How figures are built

- Default view is a **12-month rolling window**; a 3-month view is available. Single months are noisy and are not used as the basis for any claim.
- **Greater China** combines mainland China and Hong Kong. When it is on, China's imports from Hong Kong are excluded to avoid counting the same metal twice.
- "Share going to Asia" = Swiss exports to Asian partners ÷ total Swiss exports of that metal, by mass, over the trailing 12 months.

### Limitations

- Customs data records the **country of consignment**, which is not always the country of mining or the final user.
- Swiss flows include **vault transfers and re-exports**; a shipment through Switzerland is not necessarily refined there.
- **Hong Kong** acts largely as a transit point to mainland China; partner attribution between the two can shift.
- Figures are **revised** by the source authorities; the latest months may change.
- Swiss and Chinese data are compiled differently and will not reconcile exactly.

### Reproducibility

Every chart is regenerated from the raw downloads by the scripts in the public repository. Raw data is cited, not redistributed where licence terms prohibit it.

*Independent research. Not investment advice.*
""")
