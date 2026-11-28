CSS = """<style>
:root {
  --ink: #192e25;
  --forest: #21563e;
  --deep: #173e30;
  --soft: #edf2e8;
  --paper: #f8f8f3;
  --line: #dce2d8;
  --muted: #52675a;
}
html {scroll-behavior: smooth}
.stApp {background: var(--paper); color: var(--ink)}
.stApp [data-testid="stMainBlockContainer"] {
  max-width: 1380px;
  padding: calc(3.75rem + 1rem + env(safe-area-inset-top, 0px)) clamp(1rem, 3.8vw, 4rem) 3rem;
}
header[data-testid="stHeader"] {background: transparent}

.stApp .stButton button[kind="primary"],
.stApp .stButton button[data-testid="stBaseButton-primary"],
.stApp [data-testid="stFormSubmitButton"] button {
  background: var(--forest); border-color: var(--forest); color: #fff;
}
.stApp .stButton button[kind="primary"] *,
.stApp .stButton button[data-testid="stBaseButton-primary"] *,
.stApp [data-testid="stFormSubmitButton"] button * {color: #fff}

.st-key-nav {padding: 0 0 .9rem; margin-bottom: .5rem; border-bottom: 1px solid var(--line)}
.brand {display: flex; flex-direction: column; justify-content: center; padding: .15rem 0}
.brand-name {font-size: 1.65rem; font-weight: 780; letter-spacing: -.05em; line-height: 1.15; color: var(--ink)}
.brand-name span {color: var(--forest)}
.brand-sub {font-size: .78rem; color: var(--muted); margin-top: .15rem}

.stApp .st-key-nav button {
  border: 1px solid transparent; background: transparent; border-radius: 10px;
  min-height: 40px; color: var(--ink);
}
.stApp .st-key-nav button:hover {background: #eef3ea; border-color: var(--line)}
.stApp .st-key-nav button[kind="primary"],
.stApp .st-key-nav button[data-testid="stBaseButton-primary"] {
  background: var(--soft); border-color: #c5d6c1; color: var(--forest);
}
.stApp .st-key-nav button[kind="primary"] *,
.stApp .st-key-nav button[data-testid="stBaseButton-primary"] * {color: var(--forest)}
.stApp .st-key-nav button p {font-weight: 620; font-size: .92rem}

.intro {
  display: grid; grid-template-columns: 1.45fr 1fr; overflow: hidden;
  background: linear-gradient(125deg, #163b2d 0%, #1e4f3c 100%);
  border-radius: 1.15rem; margin: .85rem 0 1.4rem; min-height: 250px;
}
.intro-copy {align-self: center; padding: clamp(1.35rem, 2.8vw, 2.5rem)}
.intro .intro-copy h1 {
  color: #fff; font-size: clamp(2rem, 3.4vw, 3.15rem); font-weight: 640;
  letter-spacing: -.045em; line-height: 1.08; margin: 0; padding: 0;
}
.intro-copy p {max-width: 44ch; color: #e0e9df; font-size: .98rem; line-height: 1.55; margin: .85rem 0 1.15rem}
.intro-stats {display: flex; flex-wrap: wrap; gap: .45rem; margin-bottom: 1.25rem}
.intro-stats span {
  background: rgba(255, 255, 255, .12); color: #eef5ec; border: 1px solid rgba(255, 255, 255, .16);
  padding: .24rem .65rem; border-radius: 2rem; font-size: .78rem; font-weight: 500;
}
.intro .budget-link {
  display: inline-block; padding: .65rem 1.15rem; background: #dff29f; color: #163926;
  text-decoration: none; border-radius: 2rem; font-weight: 680; font-size: .9rem;
}
.intro .budget-link:hover {background: #d5ec87}
.intro figure {margin: 0; position: relative; min-height: 100%; background: #d6d1c3}
.intro figure img {position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover}
.hero-credit {
  position: absolute; bottom: .6rem; right: .6rem; background: rgba(248, 248, 243, .92);
  color: #243b31; padding: .2rem .55rem; border-radius: .5rem; font-size: .72rem;
}
.hero-credit a {color: inherit}

h2 {font-size: clamp(1.4rem, 2.2vw, 1.9rem)!important; letter-spacing: -.035em}
h3 {font-size: 1.15rem!important; letter-spacing: -.02em}

.st-key-filters_panel {
  background: #fff; padding: 1.1rem 1.05rem; border: 1px solid var(--line); border-radius: 14px;
}
.st-key-filters_panel label p {font-size: .88rem; font-weight: 600}
.stButton button {min-height: 40px; border-radius: 9px}
.st-key-filters_panel .stButton button {min-height: 34px; padding: .2rem .45rem}
.st-key-filters_panel .stButton button p {font-size: .8rem}

.filter-chips {display: flex; gap: .4rem; flex-wrap: wrap; align-items: center; margin: .2rem 0 .75rem}
.filter-chips span, .tag {
  border-radius: 1rem; background: var(--soft); color: var(--forest);
  padding: .22rem .62rem; font-size: .76rem; font-weight: 600;
}

.save-bar {
  display: flex; justify-content: space-between; align-items: center; gap: .75rem;
  background: #eef4e9; border: 1px solid #cddcc8; border-radius: 12px; padding: .65rem .9rem; margin: .35rem 0 .85rem;
}
.save-bar strong {color: var(--deep); font-size: .9rem}

[class*="st-key-card_"] {
  border: 1px solid #d7dfd3; border-radius: 16px; overflow: hidden; background: #fff;
  box-shadow: 0 2px 10px rgba(23, 52, 35, .04); gap: .5rem; padding-bottom: .9rem;
  transition: border-color .15s ease, box-shadow .15s ease;
}
[class*="st-key-card_"]:hover {border-color: #adc2ad; box-shadow: 0 10px 24px rgba(23, 52, 35, .08)}
[class*="st-key-card_"] [data-testid="stButton"],
[class*="st-key-card_"] [data-testid="stExpander"] {
  box-sizing: border-box; padding-inline: 1rem; width: 100%; margin: 0;
}
[class*="st-key-card_"] button {
  background: #f7faf5; border: 1px solid #cfdccf; color: var(--forest); font-weight: 620;
}
[class*="st-key-card_"] button:hover {background: #eaf3e5; border-color: var(--forest)}
[class*="st-key-card_"] [data-testid="stExpander"] details {
  border-color: #e7ede4; border-radius: 10px; background: #fafcf8;
}

.studio {
  position: relative;
  background: #eff1ec;
  border-bottom: 1px solid var(--line);
}
.studio img {width: 100%; display: block; aspect-ratio: 16 / 10; object-fit: contain}
.studio-empty {aspect-ratio: 16 / 10; display: grid; place-items: center; color: var(--muted); font-size: .85rem}
.photo-caption {display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap;
  gap:.25rem .5rem; padding:.35rem 1rem; background:#f6f7f2; font-size:.76rem; color:var(--muted)}
.studio .photo-ref {color:var(--forest); font-weight:650; text-underline-offset:3px}

.card-body {padding: .85rem 1rem .25rem; min-width: 0}
.card-meta {display: flex; justify-content: space-between; align-items: center; gap: .5rem; min-height: 22px}
.card-body .tag {
  text-transform: uppercase; font-size: .7rem; font-weight: 760;
  letter-spacing: .07em; color: var(--forest); background: transparent; padding: 0;
}
.seller-pill, .saw-badge {
  font-size: .72rem; font-weight: 620; border-radius: 999px; padding: .13rem .52rem;
  background: #f1f4ee; color: var(--muted); white-space: nowrap;
}
.saw-badge {background: var(--soft); color: var(--forest)}
.saw-badge.top {background: #dff29f; color: #163926; font-weight: 720}

.card-title {
  font-size: clamp(1.15rem,1.4vw,1.35rem); font-weight: 700; line-height: 1.25; min-height: 2.5em;
  margin: .3rem 0 .55rem; color: var(--ink); overflow-wrap: anywhere;
}
.price-row {padding:.75rem .85rem; border-radius:10px; background:#edf3e8}
.price-row small {display: block; color: var(--muted); font-weight: 560; font-size: .75rem}
.price {
  font-size: clamp(1.28rem, 1.7vw, 1.56rem); letter-spacing: -.035em; font-weight: 780;
  color: #14281f; font-variant-numeric: tabular-nums; line-height: 1.25; margin-top: .1rem;
}
.saving-line {
  display: flex; flex-wrap: wrap; align-items: center; gap: .35rem;
  min-height: 1.45rem; margin-top: .35rem; font-size: .78rem; color: var(--muted);
}
.saving-pill {
  background: #e8f3e3; color: #1f533a; font-weight: 660;
  padding: .1rem .48rem; border-radius: 999px; font-size: .73rem;
}
.card-body .specs {
  display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .55rem .75rem;
  padding: .25rem 0 .6rem; margin: .65rem 0 .15rem;
}
.spec {min-width: 0}
.spec dt {font-size: .73rem; color: var(--muted); margin: 0}
.spec dd {margin: .08rem 0 0; font-size: .85rem; line-height: 1.35; font-weight: 650; color: var(--ink); overflow-wrap: anywhere}

.cmp-wrap {overflow-x: auto; border: 1px solid var(--line); border-radius: 14px; background: #fff; margin: .6rem 0 1rem}
.cmp-table {width: 100%; border-collapse: collapse; min-width: 560px; font-size: .9rem}
.cmp-table th, .cmp-table td {padding: .75rem .9rem; border-bottom: 1px solid #edf0ea; text-align: left; vertical-align: middle}
.cmp-table thead th {background: #f5f7f1; border-bottom: 1px solid var(--line); font-weight: 650}
.cmp-table tbody th {color: var(--muted); font-weight: 600; width: 190px; background: #fafbf7}
.cmp-table tbody tr:last-child th, .cmp-table tbody tr:last-child td {border-bottom: 0}
.cmp-head {display: flex; align-items: center; gap: .65rem}
.cmp-head img {width: 64px; height: 44px; object-fit: contain; border-radius: 8px; background: #f2f4ee; border: 1px solid var(--line); flex-shrink: 0}
.cmp-head strong {display: block; font-size: .92rem; line-height: 1.25; color: var(--ink)}
.cmp-head small {color: var(--muted); font-weight: 500; font-size: .74rem}
.cmp-best {background: #f2f8ee; color: var(--deep); font-weight: 680}
.best-dot {
  display: inline-block; margin-left: .35rem; padding: .08rem .42rem; border-radius: 1rem;
  background: #dff29f; color: #163926; font-size: .7rem; font-weight: 700;
}

.est-card {
  background: linear-gradient(130deg, #173e30, #235843); color: #fff;
  border-radius: 14px; padding: 1.35rem 1.4rem; margin-bottom: 1rem;
}
.est-card small {display: block; color: #d5e4da; font-size: .82rem; font-weight: 550}
.est-price {font-size: clamp(1.75rem, 2.7vw, 2.35rem); font-weight: 760; letter-spacing: -.04em; margin: .2rem 0 .35rem; font-variant-numeric: tabular-nums}
.est-sub {color: #dff29f; font-size: .88rem; font-weight: 560}
.est-note {color: #d5e4da; font-size: .8rem; margin-top: .45rem}

.model-preview {
  display: flex; gap: 1rem; align-items: center; background: #fff; border: 1px solid var(--line);
  border-radius: 14px; padding: .85rem 1rem; margin-bottom: 1rem;
}
.model-preview img {width: 112px; height: 74px; object-fit: contain; background: #f2f4ee; border-radius: 10px; border: 1px solid #e6ebe2; flex-shrink: 0}
.model-preview strong {display: block; font-size: 1rem; color: var(--ink)}
.model-preview span {display: block; font-size: .84rem; color: var(--muted); margin-top: .2rem}

.guide-card {
  background: #fff; border: 1px solid var(--line); border-radius: 14px;
  padding: 1.1rem 1.15rem; height: 100%;
}
.guide-num {font-size: .74rem; font-weight: 750; letter-spacing: .08em; color: var(--forest); background: var(--soft); display: inline-block; padding: .15rem .5rem; border-radius: 1rem; margin-bottom: .5rem}
.guide-card h3 {margin: 0 0 .45rem; padding: 0; font-size: 1.06rem!important}
.guide-card p {font-size: .9rem; color: var(--muted); line-height: 1.55; margin: 0}

.footer {
  border-top: 1px solid var(--line); margin-top: 2.2rem; padding-top: 1.1rem;
  display: flex; justify-content: space-between; gap: 1rem; color: var(--muted); font-size: .84rem;
}
.page-single {text-align: center; color: var(--muted); font-size: .88rem; padding: .55rem 0}
a:focus-visible, button:focus-visible {outline: 3px solid #73a36b!important; outline-offset: 2px}

@media (max-width: 760px) {
  .stApp [data-testid="stMainBlockContainer"] {padding-inline: 1rem; padding-bottom: 2rem}
  .intro {grid-template-columns: 1fr; margin-top: .5rem; min-height: 0}
  .intro-copy {padding: 1.35rem}
  .intro figure {height: clamp(150px, 42vw, 220px); min-height: 0}
  .intro figure img {object-position: 50% 57%}
  .intro .intro-copy h1 {font-size: clamp(1.75rem, 7vw, 2.3rem)}
  .card-title {min-height: 0}
  .saving-line {min-height: 0}
  .footer {flex-direction: column}
  .model-preview {flex-direction: column; align-items: flex-start}
  .st-key-nav [data-testid="stHorizontalBlock"] {display: grid!important; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .3rem}
  .st-key-nav [data-testid="stColumn"] {min-width: 0!important; width: 100%!important}
  .st-key-nav [data-testid="stColumn"]:first-child {grid-column: 1 / -1}
  .st-key-nav button {padding: .25rem}
  .st-key-nav button p {font-size: .84rem}
}
</style>"""
