# Customising Patina

Everything you are likely to change lives in **`web/theme.js`**. Edit a value, save, reload the page.

## Words and identity
| Setting | What it does |
|---|---|
| `brand`, `tagline`, `edition` | Name in the header, line under it, edition label (exports use them too) |
| `question`, `dek` (+ `…Chinese`) | The guiding question and the opening paragraph, in English and Chinese |
| `bioShort`, `bio`, `photo`, `linkedin`, `email`, `github` | Overview author note and the About page. Empty fields stay hidden |
| `insights` | Your own notes. The Insights page appears in the menu once the first note exists |

## Look
| Setting | What it does |
|---|---|
| `order` | First entry is the default background (currently Midnight) |
| `backgrounds` | Each mode's colours: `accent` = Switzerland and highlights (platinum white), `direct` = corridors bypassing Switzerland, `data` = figures in the monitor, `neg` = falling values |
| `fonts`, `headlineWeight` | One clean grotesque (Inter); headlines Light (300) |
| `language` | `"en"` or `"zh"` on first visit; the header switch remembers each visitor's choice |
| `chineseNames` | Country names in the Chinese version (Hong Kong and Taiwan currently follow mainland convention: 中国香港, 中国台湾) |

## Map
| Setting | What it does |
|---|---|
| `globe.startView` | Where the map settles: `"plan"` (flat) or `"globe"` |
| `globe.mapStyle` | `"countries"` (shaded by a measure, sharp borders, like a macro map) or `"dotted"` |
| `globe.choropleth` | What colours the countries at first: `trade`, `exp`, `imp`, `yoy` or `cn` |
| `globe.intro` | The four-second opening: globe over southern Africa, turn to Switzerland, unfold into the map. Plays once per visit; skipped automatically for visitors who ask their device for reduced motion |
| `globe.dotSpacingPx` | Density of the dotted world |
| `globe.flowSpeed`, `globe.flowDensity` | 1–10: speed and density of metal travelling along the ribbons |
| `globe.labelDensity` | 1 (key hubs only) to 5 (every partner) |
| `globe.places` | Which place types appear on zoom: `mine`, `ref`, `mkt`, `vault`, `trade`. The places themselves are the `SITES` list in `index.html` |

## Scope and charts
| Setting | What it does |
|---|---|
| `metals` | `["platinum"]`. Add `"palladium"` to bring back the metal switch |
| `units` | Default unit: `"t"`, `"kg"` or `"koz"` (visitors can switch) |
| `charts` | Turn any Analysis chart off: `goldBenchmark`, `sankey`, `mirror`, `concentration`, `seasonality`, `compare` |

## Pages
Overview · Map · Countries · Analysis (question, Sankey, mirror check, concentration, seasonality, period comparison) · Events (policy and sanctions watch, events against flows) · Insights (hidden until used) · Data (downloads, exports, citation) · Methodology · About.

## Events and the policy watch
`data/events.json`. Each event carries `cat` (category), `jur` (jurisdiction), `status` and `corridor`; re-run `python -m src.export_web` after editing.

## Exports (Data page, or Export on the map)
LinkedIn 4:5 PNG · Story 9:16 PNG · 20-second video (MP4 in Safari and recent Chrome; WebM elsewhere) · one-page A4 PDF brief whose written reading is generated from the numbers. Every export is labelled while demonstration data is in use.
