CSS = """<style>
:root {--ink:#192e25;--forest:#21563e;--soft:#edf2e8;--line:#dce2d8;--muted:#52675a}
.stApp {background:#f8f8f3;color:var(--ink)}
.block-container {max-width:1420px;padding:3.2rem clamp(1.2rem,4vw,4.5rem) 3rem}
header[data-testid="stHeader"] {background:transparent}
.brand {font-size:1.65rem;font-weight:760;letter-spacing:-.055em;padding:.2rem 0}
.brand span {color:var(--forest)}
.st-key-nav {padding:0 0 1rem;border-bottom:1px solid var(--line)}
.st-key-nav button {border:0;background:transparent}
.st-key-nav button[kind="primary"] {background:var(--soft);color:var(--forest)}
.st-key-nav button p {font-weight:600;color:inherit}
.intro {display:grid;grid-template-columns:1.55fr 1fr;overflow:hidden;background:#173e30;border-radius:1.25rem;margin:1rem 0 1.5rem}
.intro-copy {align-self:center;padding:clamp(1.6rem,3.5vw,3.3rem)}
.intro .intro-copy h1 {color:#fff;font-size:clamp(2.25rem,3.8vw,3.65rem);font-weight:620;letter-spacing:-.052em;line-height:1.08;margin:0;padding:0}
.intro-copy p {max-width:42ch;color:#e0e9df;font-size:1.02rem;line-height:1.55;margin:1rem 0 1.45rem}
.intro .budget-link {display:inline-block;padding:.7rem 1.1rem;background:#dff29f;color:#163926;text-decoration:none;border-radius:2rem;font-weight:650;font-size:.94rem}
.intro figure {margin:0;position:relative;min-height:100%;background:#d6d1c3}
.intro figure img {position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
h2 {font-size:clamp(1.5rem,2.3vw,2rem)!important;letter-spacing:-.035em}
h3 {font-size:1.2rem!important;letter-spacing:-.02em}
[data-testid="stForm"] {background:#fff;padding:1.25rem;border:1px solid var(--line);border-radius:16px}
[data-testid="stForm"] label p {font-size:.9rem;font-weight:600}
.stButton button,[data-testid="stFormSubmitButton"] button {min-height:42px;border-radius:9px}
[data-testid="stFormSubmitButton"] button {background:var(--forest)!important;color:white!important}
[data-testid="stFormSubmitButton"] button p {color:white!important}
.notice {padding:.7rem 1rem;border-left:3px solid #93b493;background:var(--soft);color:#405949;border-radius:6px;font-size:.88rem}
.filter-chips {display:flex;gap:.45rem;flex-wrap:wrap}.filter-chips span,.tag {border-radius:1rem;background:var(--soft);color:var(--forest);padding:.25rem .65rem;font-size:.78rem}
[class*="st-key-card_"] {border:1px solid var(--line);border-radius:16px;overflow:hidden;background:white;box-shadow:0 4px 15px #17342308;gap:.5rem;padding-bottom:.85rem}
[class*="st-key-card_"] [data-testid="stButton"],[class*="st-key-card_"] [data-testid="stExpander"] {margin-inline:.9rem;width:calc(100% - 1.8rem)}
[class*="st-key-card_"] button {color:var(--forest);font-weight:600}
.studio {position:relative}.studio img {width:100%;display:block;aspect-ratio:1.78;object-fit:cover}
.studio span {position:absolute;bottom:.55rem;right:.55rem;background:#fffffff0;color:#405348;border-radius:1rem;padding:.1rem .5rem;font-size:.72rem}
.card-body {padding:1rem .95rem .25rem}.tag {font-weight:680;letter-spacing:.045em;display:inline-block}
.card-title {font-size:1.16rem;font-weight:650;line-height:1.3;min-height:2.6em;margin:.65rem 0 .25rem;color:var(--ink)}
.price {font-size:clamp(1.35rem,1.9vw,1.8rem);letter-spacing:-.04em;font-weight:720;color:var(--ink);font-variant-numeric:tabular-nums}
.saving {color:var(--forest);font-size:.88rem;margin:.2rem 0 .85rem}.saving:empty {display:none}
.specs {border-top:1px solid var(--line);padding-top:.55rem}
.spec {display:flex;justify-content:space-between;gap:.6rem;padding:.23rem 0;font-size:.85rem;line-height:1.45}
.spec span {color:var(--muted)}.spec b {font-weight:600;text-align:right}
.st-key-guide {padding:clamp(1.15rem,2.6vw,2.3rem);border-radius:16px;background:#eaf0e5;margin-top:1.7rem}
.guide-card {background:#fdfefb;border-radius:12px;padding:1.15rem;height:100%}
.guide-card h3 {margin:0 0 .5rem;padding:0}.guide-card p {font-size:.95rem;color:var(--muted);line-height:1.55;margin:0}
.footer {border-top:1px solid var(--line);margin-top:2rem;padding-top:1.15rem;display:flex;justify-content:space-between;gap:1rem;color:var(--muted);font-size:.85rem}
a:focus-visible,button:focus-visible {outline:3px solid #73a36b!important;outline-offset:3px}
@media(max-width:760px){
.block-container {padding:3rem 1rem 2rem}.intro {grid-template-columns:1fr;margin-top:.5rem}
.intro-copy {padding:1.5rem}.intro figure {height:clamp(140px,42vw,220px);min-height:0}.intro figure img {object-position:50% 57%}
.intro .intro-copy h1 {font-size:clamp(1.9rem,7.4vw,2.5rem)}.intro-copy p {font-size:.95rem}
.card-title {min-height:0}.footer {flex-direction:column}
.st-key-nav [data-testid="stHorizontalBlock"] {display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr));gap:.25rem}
.st-key-nav [data-testid="stColumn"] {min-width:0!important;width:100%!important}.st-key-nav [data-testid="stColumn"]:first-child {grid-column:1/-1}
.st-key-nav button {padding:.25rem}.st-key-nav button p {font-size:.85rem}
}
</style>"""
