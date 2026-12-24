/* ==========================================================================
   PATINA — THEME FILE
   Everything that defines the look, voice and behaviour of the site lives here.
   Change any value, save, reload the page. No other file needs editing.
   ========================================================================== */

window.CORRIDORS_THEME = {

  /* ---- Words ------------------------------------------------------------ */
  brand: "Patina",                        // alternative considered: "Lingot"
  tagline: "Precious-metal flows through Switzerland",
  edition: "Edition I",
  question: "Is platinum following gold east?",
  subQuestion: "And does it still need Switzerland to get there?",
  subQuestionChinese: "它是否仍需经由瑞士？",
  questionChinese: "铂金是否正在追随黄金东移？",   // used only when the site is switched to 中文
  dek: "A living atlas of how platinum travels from the mines of South Africa and Russia, through the vaults and refineries of Switzerland, to the buyers of Asia — drawn entirely from official monthly customs data.",
  dekChinese: "一部动态图集：铂金如何从南非和俄罗斯的矿山出发，经由瑞士的金库与精炼厂，流向亚洲买家——全部基于官方月度海关数据。",
  author: "Klara Cheng",

  /* ---- About the author (Overview shows `bioShort`; the About page shows `bio`) */
  bioShort: "Klara Cheng is a BBA student in Finance at the University of St. Gallen (HSG). Patina is her independent research on how platinum moves between producers, the Swiss hub and Asia.",
  bioShortChinese: "Klara Cheng 是圣加仑大学（HSG）金融方向工商管理本科生。Patina 是她独立开展的研究，关注铂金如何在生产国、瑞士枢纽与亚洲之间流动。",
  bio: [
    "Klara Cheng studies Business Administration with a specialisation in Finance at the University of St. Gallen (HSG).",
    "Before St. Gallen she completed a Bachelor of Arts in Music at the Zurich University of the Arts and performed internationally as a violin soloist. She works in German, English, Mandarin and French.",
    "Patina began as a question about whether the eastward shift long visible in gold is now under way in platinum, and whether Switzerland remains the hub through which it passes. Every figure on this site is computed from official customs statistics, and every event links to its primary source."
  ],
  linkedin: "",                           // e.g. "https://www.linkedin.com/in/…" — hidden while empty
  email: "",                              // hidden while empty
  github: "",                             // hidden while empty
  photo: "",                              // file name of a portrait placed next to index.html — hidden while empty

  /* ---- Insights: your own notes. The page appears in the menu once the first note exists.
     { date: "2027-01-15", title: "…", body: ["paragraph", "paragraph"] }                  */
  insights: [],

  /* ---- Typography — one clean grotesque, light headlines, aligned figures ---- */
  fonts: {
    serif:   '"Inter", "Helvetica Neue", Arial, sans-serif',   // headlines (set in Light)
    sans:    '"Inter", "Helvetica Neue", Arial, sans-serif',   // interface and text
    mono:    '"Inter", "Helvetica Neue", Arial, sans-serif',   // figures (tabular)
    chinese: '"Noto Sans SC", "PingFang SC", "Hiragino Sans GB", sans-serif'
  },
  headlineWeight: 300,

  /* ---- Language: "en" or "zh" at first visit; the header switch changes it ---- */
  language: "en",
  chineseNames: {
    CHE: "瑞士", CHN: "中国", HKG: "中国香港", ZAF: "南非", ZWE: "津巴布韦", RUS: "俄罗斯", JPN: "日本", IND: "印度",
    SGP: "新加坡", KOR: "韩国", TWN: "中国台湾", THA: "泰国", ARE: "阿联酋", TUR: "土耳其", USA: "美国", CAN: "加拿大",
    GBR: "英国", DEU: "德国", ITA: "意大利", BEL: "比利时", FRA: "法国", NLD: "荷兰"
  },

  /* ---- Scope ---------------------------------------------------------------- */
  metals: ["platinum"],                   // add "palladium" to bring back the metal switch
  units: "t",                             // "t" tonnes · "kg" kilograms · "koz" thousand troy ounces
  metalColours: { platinum: "#E8ECF2", palladium: "#D9B26A" },

  /* ---- Background modes ----------------------------------------------------
     The first one listed in `order` is the default.
     accent: Switzerland and highlights · direct: corridors that bypass Switzerland
     gold: the gold benchmark · data: platinum figures and the country shading (platinum silver) · neg: falling values */
  order: ["midnight", "navy", "ivory", "stone"],
  backgrounds: {
    midnight: { label: "Midnight", bg: "#0F1114", ink: "#E4E1DA", muted: "#8C8A85", faint: "#2B2E33", sphere: "#14171B", accent: "#F2F5FA", direct: "#7E9CC4", gold: "#C9A866", data: "#B4C1D1", neg: "#D9776B" },
    navy:     { label: "Navy",     bg: "#0C1724", ink: "#ECE6DA", muted: "#8E98A6", faint: "#2C3A4B", sphere: "#101E2E", accent: "#F2F5FA", direct: "#7FA6CC", gold: "#C2A162", data: "#B4C1D1", neg: "#D9776B" },
    ivory:    { label: "Ivory",    bg: "#F2EEE6", ink: "#14202E", muted: "#66707C", faint: "#C9C3B8", sphere: "#F8F5EF", accent: "#1F2A38", direct: "#2F5578", gold: "#8F6F2A", data: "#4A5B70", neg: "#A8261D" },
    stone:    { label: "Stone",    bg: "#DCD9D2", ink: "#16202B", muted: "#5E6670", faint: "#ABA79F", sphere: "#E5E2DC", accent: "#16202B", direct: "#2C4E6E", gold: "#866726", data: "#44556A", neg: "#A8261D" }
  },

  /* ---- Map behaviour ------------------------------------------------------- */
  globe: {
    startView: "plan",                    // where the map settles: "plan" (flat) or "globe"
    mapStyle: "countries",                // "countries" (shaded by a measure, sharp borders) or "dotted"
    choropleth: "trade",                  // what colours the countries: trade · exp · imp · yoy · cn
    intro: true,                          // the four-second globe-unfolds-into-map opening; once per visit
    startLon: 25, startLat: -18,          // where the intro globe begins (southern Africa)
    autoRotateDegPerSec: 1.6,             // globe view only; 0 to switch off
    dotSpacingPx: 4.2,                    // the dotted world: distance between dots on screen
    flowSpeed: 5,                         // 1 (calm) to 10 (brisk)
    flowMotion: true,                     // a faint light travelling along each flow curve; false for still curves
    flowDensity: 9,                       // 1 (sparse) to 10 (dense)
    labelDensity: 5,                      // 1 (key hubs only) to 5 (every partner)
    branchLength: 26,                     // longest monthly branch, in pixels (shown on hover)
    places: ["mine", "ref", "mkt", "vault", "trade"]   // remove any type to hide it
  },

  /* ---- Analysis charts (set false to hide one) ----------------------------- */
  charts: { goldBenchmark: true, sankey: true, mirror: true, concentration: true, seasonality: true, compare: true }
};
