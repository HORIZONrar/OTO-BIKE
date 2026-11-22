import base64
from functools import lru_cache
from html import escape
from pathlib import Path

from utils.data_loader import money


@lru_cache(maxsize=3)
def illustration(style):
    asset = Path(__file__).resolve().parents[1] / "assets" / f"{style}.jpg"
    return base64.b64encode(asset.read_bytes()).decode("ascii")


def card_html(row, rate, budget=None):
    name = row["name"].casefold()
    if any(word in name for word in ("dio", "activa", "jupiter", "access", "wego", "scooty", "vespa", "maestro")):
        style = "skuter"
    elif any(word in name for word in ("royal enfield", "jawa", "avenger")):
        style = "klasik"
    else:
        style = "sport"
    photo = illustration(style)
    distance = f"{row.km_driven:,.0f} km".replace(",", ".")
    specs = [("Harga baru", money(row.ex_showroom_price, rate)), ("Tahun", str(int(row.year))),
             ("Kepemilikan", row.owner_label), ("Jarak tempuh", distance)]
    details = "".join(f'<div class="spec"><span>{k}</span><b>{escape(v)}</b></div>' for k,v in specs)
    difference = ""
    if budget is not None:
        gap = max(0, budget - row.selling_price)
        difference = "Tepat pada batas bujet" if gap < 0.005 else f"{money(gap, rate)} di bawah bujet"
    return f"""
<div class="studio"><img src="data:image/jpeg;base64,{photo}" alt="Ilustrasi motor dari referensi desain"><span>Ilustrasi</span></div>
<div class="card-body"><div class="tag">{escape(row.brand.upper())}</div>
<div class="card-title">{escape(row['name'])}</div><div class="price">{money(row.selling_price, rate)}</div>
<div class="saving">{difference}</div><div class="specs">{details}</div>
</div>"""


GUIDES = [
    ("Hitung seluruh biaya", "Sisihkan bujet untuk perlengkapan keselamatan, servis awal, administrasi, dan dana cadangan perbaikan."),
    ("Cek riwayat motor", "Cocokkan dokumen dengan identitas kendaraan. Minta catatan servis dan tanyakan riwayat pergantian pemilik."),
    ("Periksa sebelum membeli", "Periksa ban, rem, rantai, dan mesin saat dingin. Ajak mekanik untuk menilai kondisi kendaraan secara langsung."),
]
