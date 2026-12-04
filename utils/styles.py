CSS = """<style>
:root {
  --ink: #14281e;
  --forest: #204332;
  --sage: #315641;
  --deep: #17362a;
  --soft: #e4ece4;
  --paper: #f9f7ef;
  --panel: #fffefa;
  --sand: #efece0;
  --gold: #f0cd83;
  --gold-hover: #f7dca4;
  --sunburst: #f0cd83;
  --line: #bcc9be;
  --control-border: #6c7b70;
  --muted: #35483d;
  --on-dark: #ffffff;
  --on-dark-muted: #e0ede2;
  --on-dark-accent: #ffe2a5;
}

html { scroll-behavior: smooth; }

.stApp {
  background: var(--paper);
  color: var(--ink);
}

header[data-testid="stHeader"] {
  background: var(--paper);
}

.stApp [data-testid="stAppViewContainer"],
.stApp [data-testid="stMain"],
.stApp [data-testid="stMainBlockContainer"] {
  background: var(--paper);
}

.stApp [data-testid="stMainBlockContainer"] {
  max-width: 1340px;
  margin: 0 auto;
  padding: calc(4.75rem + env(safe-area-inset-top, 0px)) clamp(1rem, 3.4vw, 3.25rem) 2.5rem;
  min-height: 100vh;
}

/* Primary & Secondary Buttons */
.stApp .stButton button,
.stApp [data-testid="stPopover"] button,
.stApp [data-testid="stDownloadButton"] button {
  min-height: 40px;
  height: auto !important;
  padding-block: .4rem;
  border-radius: 8px;
  font-weight: 650;
  transition: all .15s ease;
  white-space: normal;
  line-height: 1.3;
}
.stApp h1, .stApp h2, .stApp h3 {
  line-height: 1.25;
}
.stApp [data-testid="stHeadingWithActionElements"] h1 {
  font-size: clamp(1.8rem, 3.6vw, 3rem);
  letter-spacing: -.035em;
}
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stCaptionContainer"] p { color: var(--muted); }

.stApp .stButton button[kind="primary"],
.stApp .stButton button[data-testid="stBaseButton-primary"],
.stApp [data-testid="stFormSubmitButton"] button {
  background: var(--gold);
  border: 1.5px solid #8b641d;
  color: var(--ink);
}
.stApp .stButton button[kind="primary"] p,
.stApp .stButton button[data-testid="stBaseButton-primary"] p,
.stApp [data-testid="stFormSubmitButton"] button p {
  color: inherit;
  font-weight: 750;
}
.stApp .stButton button[kind="primary"]:hover,
.stApp .stButton button[data-testid="stBaseButton-primary"]:hover,
.stApp [data-testid="stFormSubmitButton"] button:hover {
  background: var(--gold-hover);
  border-color: var(--forest);
}

.stApp :is([data-testid="stTextInput"], [data-testid="stNumberInput"]) [data-baseweb="input"],
.stApp :is([data-testid="stSelectbox"], [data-testid="stMultiSelect"]) [data-baseweb="select"] > div:first-child {
  background-color: var(--panel);
  border-color: var(--control-border);
}
.stApp [data-testid="stNumberInput"] button {
  color: var(--forest);
  background-color: var(--soft);
}
.stApp input::placeholder {
  color: var(--muted);
  opacity: 1;
}

/* Top Utility Strip */
.top-utility { padding: .1rem 0 .35rem; }
.util-brand {
  display: flex;
  align-items: center;
  justify-content: flex-start;
  gap: .7rem;
}
.util-logo-box {
  width: 44px;
  height: 44px;
  border-radius: 10px;
  background: #FFFFFF;
  border: 1px solid var(--line);
  padding: 3px;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  flex-shrink: 0;
}
.util-logo-box img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
}
.util-wordmark {
  display: flex;
  flex-direction: column;
  line-height: 1.15;
}
.util-wordmark strong {
  font-size: 1.15rem;
  font-weight: 800;
  letter-spacing: .04em;
  color: var(--forest);
}
.util-wordmark span {
  font-size: .82rem;
  color: var(--muted);
  margin-top: 2px;
}

/* Navbar Grid (4 spacious tabs) */
.st-key-nav {
  padding: .1rem 0 .75rem;
  margin-bottom: .2rem;
  border-bottom: 1px solid var(--line);
}
.st-key-nav [data-testid="stHorizontalBlock"] {
  display: grid !important;
  grid-template-columns: minmax(13rem, 1.65fr) repeat(4, minmax(0, 1fr));
  gap: .55rem;
  align-items: center;
}
.st-key-nav [data-testid="stColumn"] {
  width: 100% !important;
  min-width: 0 !important;
}
.st-key-nav button {
  background: var(--panel);
  border: 1px solid var(--control-border);
  border-radius: 8px;
  min-height: 42px;
  padding: .35rem .7rem;
  color: var(--ink);
}
.st-key-nav button:hover {
  background: var(--sand);
  border-color: var(--forest);
}
.stApp .st-key-nav button p {
  font-size: .9rem;
  font-weight: 700;
  line-height: 1.25;
}
.st-key-nav button[kind="primary"],
.st-key-nav button[data-testid="stBaseButton-primary"] {
  background: var(--forest) !important;
  border-color: var(--forest) !important;
  color: var(--on-dark) !important;
}
.stApp .st-key-nav button[kind="primary"] p,
.stApp .st-key-nav button[data-testid="stBaseButton-primary"] p {
  color: var(--on-dark) !important;
}

/* Catalog filters */
.st-key-catalog_filters {
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 1rem;
}
.st-key-catalog_filters h3 { margin: 0; padding: 0; font-size: 1.08rem; }
.st-key-catalog_filters label p {
  font-size: .85rem;
  font-weight: 650;
  color: var(--ink);
}
.st-key-catalog_filters .stButton button {
  min-height: 36px;
  padding: .25rem .5rem;
}
.st-key-catalog_filters .stButton button p {
  font-size: .78rem;
}
.st-key-catalog_filters .stButton button[kind="primary"],
.st-key-catalog_filters .stButton button[data-testid="stBaseButton-primary"] {
  background: var(--forest) !important;
  border-color: var(--forest) !important;
  color: #FFFDF7 !important;
}
.st-key-catalog_filters .stButton button[kind="primary"] p,
.st-key-catalog_filters .stButton button[data-testid="stBaseButton-primary"] p {
  color: #FFFDF7 !important;
}

/* Catalog introduction */
.catalog-hero {
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr);
  align-items: stretch;
  background: var(--deep);
  border-radius: 16px;
  overflow: hidden;
  margin: .55rem 0 1rem;
}
.hero-copy-box {
  align-self: center;
  padding: clamp(1.35rem, 3.5vw, 3rem);
}
.stApp .catalog-hero h1.hero-title {
  color: var(--on-dark);
  font-size: clamp(2rem, 3.5vw, 3.25rem);
  font-weight: 750;
  letter-spacing: -.045em;
  line-height: 1.08;
  margin: 0 0 .7rem;
}

.stApp .catalog-hero p.hero-desc {
  color: var(--on-dark-muted);
  font-size: .95rem;
  line-height: 1.65;
  max-width: 44ch;
  margin: 0 0 1.05rem;
}
.hero-metrics {
  display: flex;
  flex-wrap: wrap;
  gap: .5rem;
  margin-bottom: 1.25rem;
}
.hero-metrics span {
  background: var(--forest);
  border: 1px solid #ffffff32;
  color: var(--on-dark);
  font-size: .76rem;
  font-weight: 650;
  padding: .28rem .7rem;
  border-radius: 999px;
}

.stApp .hero-cta {
  display: inline-block;
  background: var(--gold);
  border: 1px solid var(--gold);
  border-radius: 999px;
  color: var(--ink);
  font-weight: 750;
  padding: .68rem 1.15rem;
  text-decoration: none;
}
.stApp .hero-cta:hover { background: var(--gold-hover); }
.hero-stage {
  margin: 0;
  display: grid;
  grid-template-rows: minmax(0, 1fr) auto;
  background: var(--forest);
}
.hero-credit {
  color: var(--on-dark-muted);
  font-size: .74rem;
  padding: .4rem .85rem;
  text-align: right;
}
.stApp .catalog-hero .hero-credit a { color: var(--on-dark-muted); }
.hero-bike-frame {
  position: relative;
  min-height: 240px;
}
.hero-bike-frame img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
}

/* Section Headings */
.section-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  flex-wrap: wrap;
  gap: .75rem 1.25rem;
  margin: 2.2rem 0 1rem;
}
.section-head h2 {
  margin: 0 !important;
  padding: 0 !important;
  color: var(--forest);
  font-size: clamp(1.5rem, 2.3vw, 2rem) !important;
  font-weight: 800 !important;
  letter-spacing: -.03em;
  line-height: 1.2;
}
.section-sub {
  color: var(--muted);
  font-size: .88rem;
  max-width: 46ch;
  line-height: 1.55;
}

/* Featured Dark Green Showcase ("Pilihan Unggulan Minggu Ini") */
.st-key-featured_box {
  background: var(--forest);
  border-radius: 14px;
  padding: clamp(1.35rem, 2.8vw, 2.3rem);
  margin: .5rem 0 1.75rem;
  color: #FAF4E4;
}
.st-key-featured_box button[kind="secondary"],
.st-key-featured_box button[data-testid="stBaseButton-secondary"] {
  background: rgba(255, 253, 247, 0.14);
  border: 1.5px solid rgba(255, 253, 247, 0.42);
  color: #FFFDF7;
}
.st-key-featured_box button[kind="secondary"] *,
.st-key-featured_box button[data-testid="stBaseButton-secondary"] * {
  color: #FFFDF7 !important;
}
.st-key-featured_box button[kind="secondary"]:hover,
.st-key-featured_box button[data-testid="stBaseButton-secondary"]:hover {
  background: rgba(255, 253, 247, 0.24);
  border-color: var(--gold);
}
.feat-copy {
  padding: .35rem .2rem;
}
.feat-kicker {
  display: inline-block;
  font-size: .7rem;
  font-weight: 750;
  letter-spacing: .1em;
  text-transform: uppercase;
  color: var(--gold);
  margin-bottom: .4rem;
}
.feat-title {
  color: #FFFFFF;
  font-size: clamp(1.35rem, 2vw, 1.72rem);
  font-weight: 800;
  letter-spacing: -.025em;
  line-height: 1.22;
  margin: 0 0 .4rem;
}
.feat-sub {
  color: #D7E2D4;
  font-size: .84rem;
  font-weight: 550;
  line-height: 1.45;
  margin-bottom: .65rem;
}
.feat-desc {
  color: #E7EFE4;
  font-size: .88rem;
  line-height: 1.62;
  margin: 0 0 .9rem;
}
.feat-price-line {
  display: inline-flex;
  align-items: center;
  gap: .55rem;
  background: rgba(255, 253, 247, 0.12);
  border: 1px solid rgba(232, 195, 125, 0.45);
  padding: .4rem .8rem;
  border-radius: 8px;
  color: var(--on-dark-accent);
  font-weight: 800;
  font-size: 1.05rem;
  margin-bottom: .6rem;
}
.feat-stage {
  background: var(--sage);
  border-radius: 12px;
  padding: 12px;
  box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.08);
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.feat-stage-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: .5rem;
  flex-wrap: wrap;
}
.feat-badge-year {
  color: #E7EFE4;
  font-size: .74rem;
  font-weight: 650;
  letter-spacing: .04em;
  text-transform: uppercase;
}
.feat-badge-price {
  background: var(--gold);
  color: var(--ink);
  font-size: .74rem;
  font-weight: 800;
  padding: .24rem .68rem;
  border-radius: 999px;
}
.feat-photo-box {
  position: relative;
  width: 100%;
  height: 225px;
  background: var(--panel);
  border-radius: 8px;
  padding: 12px;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}
.feat-photo-box img {
  width: 100% !important;
  height: 100% !important;
  max-width: 100% !important;
  max-height: 100% !important;
  object-fit: contain !important;
  object-position: center !important;
  border-radius: 6px;
  display: block;
}
.feat-divider {
  border: 0;
  border-top: 1px solid rgba(255, 255, 255, 0.16);
  margin: 1.35rem 0;
}

/* Landing Category Rail ("Koleksi Motor Kami") */
.st-key-cat_rail button {
  justify-content: flex-start !important;
  background: transparent;
  border: 1px solid transparent;
  border-left: 3px solid transparent;
  border-radius: 6px;
  min-height: 38px;
  padding: .3rem .65rem;
  color: var(--muted);
}
.st-key-cat_rail button p {
  font-size: .76rem !important;
  font-weight: 700 !important;
  letter-spacing: .05em;
  text-transform: uppercase;
  text-align: left;
  line-height: 1.3;
}
.st-key-cat_rail button:hover {
  background: var(--sand);
  color: var(--forest);
}
.st-key-cat_rail button[kind="primary"],
.st-key-cat_rail button[data-testid="stBaseButton-primary"] {
  background: var(--gold) !important;
  border-color: #D3A85B !important;
  color: var(--ink) !important;
}

/* Focused Search & Catalog Dock */
.st-key-search_dock {
  background: var(--panel);
  border: 1px solid var(--line);
  border-top: 3px solid var(--forest);
  border-radius: 12px;
  padding: 1rem 1.1rem .85rem;
  margin-bottom: .85rem;
  box-shadow: 0 6px 20px rgba(31, 53, 36, 0.05);
}
.st-key-search_dock label p {
  font-size: .78rem !important;
  font-weight: 700 !important;
  color: var(--forest);
}
.st-key-quick_pills [data-testid="stHorizontalBlock"] {
  display: grid !important;
  grid-template-columns: repeat(auto-fit, minmax(128px, 1fr));
  gap: .45rem;
  margin-top: .35rem;
}
.st-key-quick_pills [data-testid="stColumn"] {
  width: 100% !important;
  min-width: 0 !important;
}
.st-key-quick_pills button {
  min-height: 34px !important;
  border-radius: 999px !important;
  padding: .2rem .6rem !important;
  background: var(--paper);
  border: 1px solid var(--line);
  color: var(--forest);
}
.st-key-quick_pills button p {
  font-size: .74rem !important;
  font-weight: 650 !important;
  line-height: 1.2;
}
.st-key-quick_pills button:hover {
  background: var(--soft);
  border-color: var(--forest);
}
.st-key-quick_pills button[kind="primary"],
.st-key-quick_pills button[data-testid="stBaseButton-primary"] {
  background: var(--forest) !important;
  border-color: var(--forest) !important;
  color: #FFFDF7 !important;
}
.st-key-quick_pills button[kind="primary"] *,
.st-key-quick_pills button[data-testid="stBaseButton-primary"] * {
  color: #FFFDF7 !important;
}

/* Active Chips & Save Bar */
.filter-chips {
  display: flex;
  gap: .45rem;
  flex-wrap: wrap;
  align-items: center;
  margin: .4rem 0 .65rem;
}
.filter-chips span, .tag {
  border-radius: 999px;
  background: var(--soft);
  border: 1px solid #C9D8C2;
  color: var(--forest);
  padding: .22rem .65rem;
  font-size: .74rem;
  font-weight: 650;
}
.save-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: .45rem .8rem;
  background: var(--soft);
  border: 1px solid #C6D7C1;
  border-radius: 10px;
  padding: .6rem .9rem;
  margin: .35rem 0 .75rem;
}
.save-bar strong { color: var(--deep); font-size: .88rem; }
.save-bar span { color: var(--forest); font-size: .8rem; font-weight: 550; }

/* Product Card — Clean Non-Overlapping Studio Header + Uncropped Frame */
[class*="st-key-card_"] {
  border: 1px solid var(--line);
  border-radius: 12px;
  overflow: hidden;
  background: var(--panel);
  box-shadow: 0 3px 12px rgba(31, 53, 36, 0.045);
  gap: .45rem;
  padding-bottom: .9rem;
  transition: border-color .15s ease, box-shadow .15s ease;
}
[class*="st-key-card_"]:hover {
  border-color: #9FB99F;
  box-shadow: 0 12px 28px rgba(31, 53, 36, 0.09);
}
[class*="st-key-card_"] [data-testid="stButton"],
[class*="st-key-card_"] [data-testid="stExpander"] {
  box-sizing: border-box;
  padding-inline: .95rem;
  width: 100%;
  margin: 0;
}
[class*="st-key-card_"] button {
  background: var(--paper);
  border: 1px solid #D3C8AF;
  color: var(--ink);
  font-weight: 700;
  font-size: .8rem;
  min-height: 38px;
}
[class*="st-key-card_"] button:hover {
  background: var(--gold);
  border-color: var(--forest);
  color: var(--ink);
}
[class*="st-key-card_"] [data-testid="stExpander"] details {
  border-color: var(--line);
  border-radius: 8px;
  background: var(--paper);
}

.studio {
  background: #F4ECDA;
  border-bottom: 1px solid var(--line);
  overflow: hidden;
}
.motor-frame {
  width: 100%;
  aspect-ratio: 4 / 3;
  padding: clamp(.65rem, 1.4vw, 1.25rem);
  box-sizing: border-box;
  display: grid;
  grid-template: minmax(0, 1fr) / minmax(0, 1fr);
  place-items: center;
  background: var(--sand);
}
.studio .motor-frame img {
  width: auto;
  height: auto;
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
  display: block;
  box-shadow: 0 4px 12px #213a2722;
}
.studio-empty {
  aspect-ratio: 4 / 3;
  display: grid;
  place-items: center;
  color: var(--muted);
  font-size: .85rem;
}
.photo-caption {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: .25rem .5rem;
  padding: .34rem .9rem;
  background: var(--sand);
  font-size: .73rem;
  color: var(--muted);
}
.studio .photo-ref {
  color: var(--forest);
  font-weight: 700;
  text-underline-offset: 3px;
}

.card-body { padding: .8rem .95rem .25rem; min-width: 0; }
.card-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: .35rem .5rem;
  margin-bottom: .25rem;
}
.card-body .tag {
  text-transform: uppercase;
  font-size: .68rem;
  font-weight: 800;
  letter-spacing: .07em;
  color: var(--forest);
  background: transparent;
  border: 0;
  padding: 0;
}
.seller-pill, .saw-badge {
  font-size: .69rem;
  font-weight: 700;
  border-radius: 999px;
  padding: .14rem .52rem;
  background: var(--sand);
  color: var(--forest);
  white-space: nowrap;
}
.saw-badge { background: var(--soft); color: var(--forest); }
.saw-badge.top { background: var(--sunburst); color: var(--ink); font-weight: 800; }

.card-title {
  font-size: clamp(1.06rem, 1.3vw, 1.2rem);
  font-weight: 800;
  line-height: 1.3;
  margin: .2rem 0 .25rem;
  color: var(--ink);
  overflow-wrap: anywhere;
}
.card-category {
  color: var(--muted);
  font-size: .78rem;
  margin-bottom: .65rem;
}
.price-row {
  padding: .65rem .8rem;
  border-left: 3.5px solid var(--gold);
  border-radius: 6px;
  background: var(--forest);
}
.price-row small {
  display: block;
  color: #DAE4D6;
  font-weight: 550;
  font-size: .71rem;
  line-height: 1.3;
}
.price {
  font-size: clamp(1.18rem, 1.5vw, 1.4rem);
  letter-spacing: -.025em;
  font-weight: 800;
  color: var(--on-dark-accent);
  font-variant-numeric: tabular-nums;
  line-height: 1.25;
  margin-top: .1rem;
}
.saving-line {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: .35rem;
  margin-top: .38rem;
  font-size: .74rem;
  line-height: 1.35;
  color: #E7EFE4;
}
.saving-pill {
  background: var(--gold);
  color: var(--ink);
  font-weight: 750;
  padding: .1rem .5rem;
  border-radius: 999px;
  font-size: .69rem;
}
.card-body .specs {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: .55rem .7rem;
  padding: .25rem 0 .45rem;
  margin: .6rem 0 .1rem;
}
.spec { min-width: 0; }
.spec dt { font-size: .71rem; color: var(--muted); margin: 0; line-height: 1.3; }
.spec dd {
  margin: .1rem 0 0;
  font-size: .82rem;
  line-height: 1.35;
  font-weight: 700;
  color: var(--ink);
  overflow-wrap: anywhere;
}

/* Editorial Split Collage ("Keputusan Cerdas Berbasis Data Nyata") */
.st-key-story_box {
  background: var(--forest);
  border-radius: 14px;
  padding: clamp(1.35rem, 2.8vw, 2.3rem);
  margin: 2rem 0 1.6rem;
  color: #FAF4E4;
}
.collage-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: .65rem;
}
.collage-tile {
  background: var(--panel);
  border-radius: 10px;
  padding: 6px;
  height: 138px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  box-shadow: 0 6px 14px rgba(13, 27, 16, 0.22);
}
.collage-tile img {
  width: 100% !important;
  height: 100% !important;
  object-fit: contain !important;
  border-radius: 6px;
  display: block;
}
.story-copy h3 {
  color: #FFFFFF !important;
  font-size: clamp(1.45rem, 2.3vw, 1.95rem) !important;
  font-weight: 800 !important;
  line-height: 1.2 !important;
  margin: 0 0 .75rem !important;
  padding: 0 !important;
}
.story-copy p {
  color: #E3ECE0;
  font-size: .92rem;
  line-height: 1.65;
  margin: 0 0 1rem;
}
.story-list {
  display: flex;
  flex-wrap: wrap;
  gap: .45rem;
  margin-bottom: .85rem;
}
.story-list span {
  background: rgba(255, 253, 247, 0.12);
  border: 1px solid rgba(255, 253, 247, 0.22);
  color: #FFFDF7;
  font-size: .75rem;
  font-weight: 600;
  padding: .25rem .65rem;
  border-radius: 999px;
}

/* Testimonials Section */

/* Comparison Table & Estimator & Guide Cards */
.cmp-wrap {
  overflow-x: auto;
  border: 1px solid var(--line);
  border-radius: 14px;
  background: var(--panel);
  margin: .6rem 0 1rem;
}
.cmp-table { width: 100%; border-collapse: collapse; min-width: 560px; font-size: .9rem; }
.cmp-table th, .cmp-table td {
  padding: .75rem .9rem;
  border-bottom: 1px solid #EDE5D0;
  text-align: left;
  vertical-align: middle;
}
.cmp-table thead th { background: var(--sand); border-bottom: 1px solid var(--line); font-weight: 700; }
.cmp-table tbody th { color: var(--ink); font-weight: 650; width: 190px; background: var(--sand); }
.cmp-table tbody tr:last-child th, .cmp-table tbody tr:last-child td { border-bottom: 0; }
.cmp-head { display: flex; align-items: center; gap: .65rem; }
.cmp-head img {
  width: 68px;
  height: 48px;
  object-fit: contain;
  border-radius: 8px;
  background: #F4ECDA;
  border: 1px solid var(--line);
  padding: 2px;
  flex-shrink: 0;
}
.cmp-head strong { display: block; font-size: .92rem; line-height: 1.25; color: var(--ink); }
.cmp-head small { color: var(--muted); font-weight: 500; font-size: .74rem; }
.cmp-best { background: var(--soft); color: var(--deep); font-weight: 700; }
.best-dot {
  display: inline-block;
  margin-left: .35rem;
  padding: .08rem .45rem;
  border-radius: 999px;
  background: var(--gold);
  color: var(--ink);
  font-size: .68rem;
  font-weight: 800;
}

.est-card {
  background: var(--forest);
  border-left: 4px solid var(--gold);
  color: #FFFDF7;
  border-radius: 14px;
  padding: 1.35rem 1.4rem;
  margin-bottom: 1rem;
}
.est-card small { display: block; color: var(--on-dark-muted); font-size: .82rem; font-weight: 550; }
.est-price {
  font-size: clamp(1.75rem, 2.7vw, 2.35rem);
  font-weight: 800;
  letter-spacing: -.04em;
  margin: .2rem 0 .35rem;
  color: var(--on-dark-accent);
  font-variant-numeric: tabular-nums;
}
.est-sub { color: var(--on-dark); font-size: .88rem; font-weight: 600; }
.est-note { color: var(--on-dark-muted); font-size: .8rem; margin-top: .45rem; }

.model-preview {
  display: flex;
  gap: 1rem;
  align-items: center;
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: .85rem 1rem;
  margin-bottom: 1rem;
}
.model-preview img {
  width: 118px;
  height: 80px;
  object-fit: contain;
  background: #F4ECDA;
  border-radius: 10px;
  border: 1px solid var(--line);
  padding: 4px;
  flex-shrink: 0;
}
.model-preview strong { display: block; font-size: 1rem; color: var(--ink); }
.model-preview span { display: block; font-size: .84rem; color: var(--muted); margin-top: .2rem; }

[class*="st-key-guide_step_"],
.st-key-guide_costs,
.st-key-guide_checklist,
.st-key-sell_inputs,
.st-key-sell_empty,
.st-key-saved_empty {
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: clamp(.9rem, 1.8vw, 1.3rem);
  color: var(--ink);
}
.st-key-sell_empty, .st-key-saved_empty { border-left: 3px solid var(--sage); }
.guide-card { min-height: 9rem; }
.guide-num {
  font-size: .72rem;
  font-weight: 800;
  letter-spacing: .08em;
  color: var(--forest);
  background: var(--soft);
  display: inline-block;
  padding: .15rem .55rem;
  border-radius: 999px;
  margin-bottom: .5rem;
}
.guide-card h3 { margin: 0 0 .45rem; padding: 0; font-size: 1.05rem !important; color: var(--forest); }
.guide-card p { font-size: .88rem; color: var(--muted); line-height: 1.55; margin: 0; }

/* Editorial Footer Box */
.footer-box {
  background: var(--sand);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 1.5rem 1.65rem 1.1rem;
  margin-top: 2.2rem;
}
.footer-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.4rem;
  padding-bottom: 1.15rem;
  border-bottom: 1px solid var(--line);
}
.footer-box h4 {
  margin: 0 0 .5rem;
  color: var(--forest);
  font-size: .92rem;
  font-weight: 800;
}
.footer-box p, .footer-box li {
  margin: 0 0 .35rem;
  color: var(--muted);
  font-size: .8rem;
  line-height: 1.55;
  list-style: none;
}
.footer-box ul { margin: 0; padding: 0; }
.footer-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: .75rem;
  padding-top: .85rem;
  color: var(--muted);
  font-size: .76rem;
}
.back-top-link {
  display: inline-block;
  color: var(--forest) !important;
  font-weight: 750;
  font-size: .8rem;
  text-decoration: none;
  background: var(--panel);
  border: 1px solid var(--line);
  padding: .35rem .8rem;
  border-radius: 999px;
}
.back-top-link:hover {
  background: var(--gold);
  border-color: var(--forest);
}

a:focus-visible, button:focus-visible {
  outline: 2px solid var(--forest) !important;
  outline-offset: 2px;
  box-shadow: 0 0 0 2px var(--panel);
}

#oto-top, #pencarian-motor, #hasil-motor { scroll-margin-top: 4.75rem; }
.st-key-catalog_toolbar {
  padding-bottom: .4rem;
}
.st-key-catalog_toolbar [data-baseweb="input"] {
  background: var(--panel);
  border: 1px solid var(--control-border);
}
.st-key-catalog_toolbar [data-baseweb="input"]:focus-within {
  border-color: var(--forest);
}
.stApp .back-to-search { color: var(--forest); font-weight: 750; text-underline-offset: 3px; }

@media (max-width: 860px) {
  .stApp [data-testid="stMainBlockContainer"] { padding-inline: .9rem; padding-bottom: 2rem; }
  .top-utility { text-align: left; }
  .st-key-nav [data-testid="stHorizontalBlock"] {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
  .st-key-nav [data-testid="stColumn"]:first-child { grid-column: 1 / -1; }
  .card-title { min-height: 0; }
  .model-preview { flex-direction: column; align-items: flex-start; }
}
@media (max-width: 700px) {
  .catalog-hero { grid-template-columns: minmax(0, 1fr); }
  .hero-bike-frame { min-height: 0; aspect-ratio: 16 / 10; }
  .st-key-catalog_grid > [data-testid="stHorizontalBlock"] { flex-direction: column; }
  .st-key-catalog_grid > [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] { width: 100%; }
}
@media (max-width: 540px) {
  .guide-card { min-height: 0; }
  .footer-grid { grid-template-columns: 1fr; }
  [class*="st-key-pagination_"] [data-testid="stHorizontalBlock"] {
    display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .4rem;
  }
  [class*="st-key-pagination_"] [data-testid="stColumn"] { min-width: 0; width: 100%; }
  [class*="st-key-pagination_"] [data-testid="stColumn"]:nth-child(2) { grid-area: 1 / 1 / 2 / -1; }
}
</style>"""
