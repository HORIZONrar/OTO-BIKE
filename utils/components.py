import base64
import json
from functools import lru_cache
from html import escape
from pathlib import Path

from utils.data_loader import money


ASSETS = Path(__file__).resolve().parents[1] / "assets"
PHOTO_LABELS = {"model": "Foto referensi model", "series": "Foto referensi seri", "type": "Contoh jenis motor"}


@lru_cache(maxsize=1)
def photo_catalog():
    return json.loads((ASSETS / "foto_motor.json").read_text(encoding="utf-8"))


def model_photo(name):
    catalog = photo_catalog()
    match = catalog["models"].get(" ".join(name.casefold().split()))
    if match:
        photo = catalog["photos"][match["photo"]]
        return {**photo, "reference_url": match.get("reference_url")}, PHOTO_LABELS[match["level"]]
    return None, "Foto belum tersedia"


@lru_cache(maxsize=None)
def photo_base64(asset_name):
    asset = ASSETS / f"{asset_name}.jpg"
    return base64.b64encode(asset.read_bytes()).decode("ascii")


def card_html(row, rate, budget=None):
    photo, label = model_photo(row["name"])
    if photo:
        image = photo_base64(photo["asset"])
        alt = escape(photo["model"])
        picture = (f'<img src="data:image/jpeg;base64,{image}" alt="{alt}" '
                   'style="object-fit:contain;background:#eef0eb">')
        if label != PHOTO_LABELS["model"] and photo["reference_url"]:
            url = escape(photo["reference_url"])
            name = escape(row["name"].strip())
            picture = (f'<a href="{url}" target="_blank" rel="noopener noreferrer" '
                       f'aria-label="Lihat foto {name} di situs rujukan">{picture}'
                       f'<span>{label} · Lihat model ↗</span></a>')
        else:
            picture += f'<span>{label}</span>'
        media = f'<div class="studio">{picture}</div>'
    else:
        media = f'<div class="studio">{label}</div>'
    distance = f"{row.km_driven:,.0f} km".replace(",", ".")
    specs = [("Harga baru", money(row.ex_showroom_price, rate)), ("Tahun", str(int(row.year))),
             ("Kepemilikan", row.owner_label), ("Jarak tempuh", distance)]
    details = "".join(f'<div class="spec"><dt>{k}</dt><dd>{escape(v)}</dd></div>' for k,v in specs)
    difference = ""
    if budget is not None:
        gap = max(0, budget - row.selling_price)
        difference = "Tepat pada batas bujet" if gap < 0.005 else f"{money(gap, rate)} di bawah bujet"
    return f"""
{media}
<div class="card-body"><div class="tag">{escape(row.brand)}</div>
<div class="card-title">{escape(row['name'])}</div><div class="price-block"><small>Harga jual</small><div class="price">{money(row.selling_price, rate)}</div>
<div class="saving">{difference}</div></div><dl class="specs">{details}</dl>
</div>"""


GUIDES = [
    ("Hitung seluruh biaya", "Sisihkan bujet untuk perlengkapan keselamatan, servis awal, administrasi, dan dana cadangan perbaikan."),
    ("Cek riwayat motor", "Cocokkan dokumen dengan identitas kendaraan. Minta catatan servis dan tanyakan riwayat pergantian pemilik."),
    ("Periksa sebelum membeli", "Periksa ban, rem, rantai, dan mesin saat dingin. Ajak mekanik untuk menilai kondisi kendaraan secara langsung."),
]
