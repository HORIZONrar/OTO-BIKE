import base64
import json
from functools import lru_cache
from html import escape
from pathlib import Path
import pandas as pd

from utils.data_loader import SELLER_LABELS, money


ASSETS = Path(__file__).resolve().parents[1] / "assets"
PHOTO_LABELS = {
    "model": "Foto model",
    "series": "Foto seri",
    "type": "Contoh jenis",
}


def compact_rupiah(value, rate=None):
    if pd.isna(value):
        return "—"
    rp = float(value) * (rate if rate is not None else 1)
    if rp >= 1_000_000:
        jt = rp / 1_000_000
        text = f"{jt:.1f}".rstrip("0").rstrip(".").replace(".", ",")
        return f"Rp{text} jt"
    if rp >= 1_000:
        return f"Rp{round(rp / 1_000)} rb"
    return f"Rp{round(rp)}"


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


def featured_stage_html(row, rate, seal_top, seal_sub):
    photo, label = model_photo(row["name"])
    if photo:
        image = photo_base64(photo["asset"])
        alt = escape(photo["model"])
        img_tag = f'<img src="data:image/jpeg;base64,{image}" alt="{alt}">'
    else:
        img_tag = f'<span style="color:#5B6C5B;font-size:.85rem;">{escape(label)}</span>'

    return (
        '<div class="feat-stage">'
        '<div class="feat-stage-bar">'
        f'<span class="feat-badge-year">{escape(seal_sub)}</span>'
        f'<span class="feat-badge-price">{escape(seal_top)}</span>'
        '</div>'
        f'<div class="feat-photo-box">{img_tag}</div>'
        '</div>'
    )


def card_html(row, rate, budget=None, rank=None, saw_score=None):
    photo, label = model_photo(row["name"])
    saving_pct = None
    if pd.notna(row.ex_showroom_price) and row.ex_showroom_price > row.selling_price:
        pct = round((1 - row.selling_price / row.ex_showroom_price) * 100)
        if pct >= 5:
            saving_pct = pct

    cat_label = row.category if "category" in row and pd.notna(row.category) else "Unit Motor"

    if photo:
        image = photo_base64(photo["asset"])
        alt = escape(photo["model"])
        ref_badge = ""
        if label != PHOTO_LABELS["model"] and photo["reference_url"]:
            url = escape(photo["reference_url"])
            name = escape(row["name"].strip())
            ref_badge = (
                f'<a class="photo-ref" href="{url}" target="_blank" rel="noopener noreferrer" '
                f'aria-label="Lihat foto {name} di situs rujukan">Lihat model ↗</a>'
            )
        media = (
            f'<div class="studio">'
            f'<div class="motor-frame"><img src="data:image/jpeg;base64,{image}" alt="{alt}"></div>'
            f'<div class="photo-caption"><span>{label}</span>{ref_badge}</div></div>'
        )
    else:
        media = f'<div class="studio studio-empty">{label}</div>'

    distance = f"{row.km_driven:,.0f} km".replace(",", ".")
    showroom_label = "Tidak tercatat" if pd.isna(row.ex_showroom_price) else money(row.ex_showroom_price, rate)
    specs = [
        ("Tahun", str(int(row.year))),
        ("Jarak tempuh", distance),
        ("Kepemilikan", row.owner_label),
        ("Harga baru", showroom_label),
    ]
    details = "".join(f'<div class="spec"><dt>{k}</dt><dd>{escape(v)}</dd></div>' for k, v in specs)

    saving_parts = []
    if saving_pct is not None:
        saving_parts.append(f'<span class="saving-pill">{saving_pct}% di bawah harga baru</span>')
    if budget is not None:
        gap = max(0, budget - row.selling_price)
        gap_txt = "Tepat pada batas bujet" if gap < 0.005 else f"{money(gap, rate)} di bawah bujet"
        saving_parts.append(f"<span>{escape(gap_txt)}</span>")
    saving_html = f'<div class="saving-line">{"".join(saving_parts)}</div>' if saving_parts else ""

    if rank is not None and saw_score is not None:
        top_cls = " top" if rank <= 3 else ""
        rank_html = f'<span class="saw-badge{top_cls}">#{rank} · Skor {saw_score:.2f}</span>'
    else:
        seller = SELLER_LABELS.get(row.seller_type, row.seller_type)
        rank_html = f'<span class="seller-pill">{escape(seller)}</span>'

    return f"""
{media}
<div class="card-body">
  <div class="card-meta"><span class="tag">{escape(row.brand)}</span>{rank_html}</div>
  <div class="card-title">{escape(row['name'])}</div>
  <div class="card-category">{escape(cat_label)}</div>
  <div class="price-row">
    <small>Harga jual tercatat</small>
    <div class="price">{money(row.selling_price, rate)}</div>
    {saving_html}
  </div>
  <dl class="specs">{details}</dl>
</div>"""


def comparison_table_html(bikes, rate, saw_scores=None):
    cols = []
    for _, row in bikes.iterrows():
        photo, _ = model_photo(row["name"])
        thumb = (
            f'<img src="data:image/jpeg;base64,{photo_base64(photo["asset"])}" alt="{escape(photo["model"])}">'
            if photo else ""
        )
        cols.append(
            f'<th><div class="cmp-head">{thumb}'
            f'<div><span class="tag">{escape(row.brand)}</span>'
            f'<strong>{escape(row["name"])}</strong>'
            f'<small>Baris {int(row.id) + 2}</small></div></div></th>'
        )

    owner_rank = {"1st owner": 1, "2nd owner": 2, "3rd owner": 3, "4th owner": 4, "4th owner & above": 4}
    rows_data = []

    def add_row(label, values, best_idx=None):
        cells = []
        for idx, val in enumerate(values):
            cls = ' class="cmp-best"' if best_idx is not None and idx in best_idx else ""
            badge = ' <span class="best-dot">Terbaik</span>' if cls else ""
            cells.append(f"<td{cls}>{escape(val)}{badge}</td>")
        rows_data.append(f"<tr><th>{label}</th>{''.join(cells)}</tr>")

    prices = bikes.selling_price.tolist()
    min_p = min(prices)
    add_row(
        "Harga jual",
        [money(p, rate) for p in prices],
        {i for i, p in enumerate(prices) if p == min_p} if len(prices) > 1 else None,
    )

    showrooms = bikes.ex_showroom_price.tolist()
    add_row("Harga baru (ex-showroom)", [money(v, rate) for v in showrooms])

    years = [int(y) for y in bikes.year.tolist()]
    max_y = max(years)
    add_row(
        "Tahun produksi",
        [str(y) for y in years],
        {i for i, y in enumerate(years) if y == max_y} if len(years) > 1 and len(set(years)) > 1 else None,
    )

    kms = [int(k) for k in bikes.km_driven.tolist()]
    min_k = min(kms)
    add_row(
        "Jarak tempuh",
        [f"{k:,} km".replace(",", ".") for k in kms],
        {i for i, k in enumerate(kms) if k == min_k} if len(kms) > 1 and len(set(kms)) > 1 else None,
    )

    km_per_year = [round(k / max(1, 2026 - y)) for k, y in zip(kms, years)]
    add_row("Rata-rata pakai/tahun", [f"{v:,} km/thn".replace(",", ".") for v in km_per_year])

    o_nums = [owner_rank.get(o, 4) for o in bikes.owner.tolist()]
    min_o = min(o_nums)
    add_row(
        "Kepemilikan",
        bikes.owner_label.tolist(),
        {i for i, o in enumerate(o_nums) if o == min_o} if len(o_nums) > 1 and len(set(o_nums)) > 1 else None,
    )

    add_row("Jenis penjual", [SELLER_LABELS.get(s, s) for s in bikes.seller_type.tolist()])

    if saw_scores is not None:
        scores = [saw_scores.get(row.id) for _, row in bikes.iterrows()]
        valid = [s for s in scores if s is not None]
        max_s = max(valid) if valid else None
        add_row(
            "Skor SAW (Seimbang)",
            [f"{s:.3f}" if s is not None else "—" for s in scores],
            {i for i, s in enumerate(scores) if s == max_s} if max_s is not None and len(set(valid)) > 1 else None,
        )

    return (
        '<div class="cmp-wrap"><table class="cmp-table">'
        f'<thead><tr><th>Kriteria</th>{"".join(cols)}</tr></thead>'
        f'<tbody>{"".join(rows_data)}</tbody>'
        '</table></div>'
    )


BUYING_STEPS = [
    (
        "01",
        "Hitung seluruh biaya",
        "Jangan cuma patok harga jual. Siapkan dana balik nama, pajak tahunan, servis awal, dan helm yang layak.",
        ["Biaya balik nama & pajak daerah sekitar 1–2% nilai kendaraan", "Sisihkan Rp250.000–Rp500.000 untuk oli, busi, dan kampas rem awal"],
    ),
    (
        "02",
        "Cocokkan dokumen unit",
        "Pastikan nomor rangka dan nomor mesin di unit persis sama dengan STNK dan BPKB asli.",
        ["Cek status pajak tahunan secara daring di Samsat daerah", "Utamakan penjual yang bersedia menunjukkan KTP sesuai BPKB"],
    ),
    (
        "03",
        "Periksa mesin saat dingin",
        "Datang sebelum mesin dipanaskan. Starter harus responsif, suara halus, dan knalpot tidak berasap pekat.",
        ["Periksa rembesan oli di blok mesin dan suspensi depan", "Cek warna oli lewat dipstick: hitam pekat tanda jarang diservis"],
    ),
    (
        "04",
        "Uji jalan & kaki-kaki",
        "Coba rem depan-belakang, cek kelurusan setang, ketebalan ban, serta tegangan rantai atau respons CVT.",
        ["Pastikan seluruh lampu, sein, klakson, dan indikator spidometer aktif", "Jika masih ragu, ajak mekanik tepercaya saat survei unit"],
    ),
    (
        "05",
        "Transaksi aman & lengkap",
        "Bertemu langsung di tempat aman, hindari DP sebelum cek unit langsung, dan buat kwitansi bermaterai.",
        ["Minta kunci utama, kunci cadangan, dan buku servis jika tersedia", "Segera proses balik nama agar urusan pajak berikutnya lancar"],
    ),
    (
        "06",
        "Waspadai harga terlalu miring",
        "Harga jauh di bawah pasaran sering menandakan masalah dokumen, bekas tabrakan, atau odometer tidak wajar.",
        ["Bandingkan odometer dengan keausan pijakan kaki, grip gas, dan piringan cakram", "Gunakan fitur Taksir Harga & Pembanding untuk patokan awal"],
    ),
]

GUIDES = [(title, detail) for _, title, detail, _ in BUYING_STEPS]

INSPECTION_GROUPS = {
    "Dokumen & Riwayat": [
        "STNK & BPKB asli tersedia dan pajak aktif",
        "Nomor rangka & nomor mesin cocok dengan surat",
        "Riwayat servis rutin dan kunci cadangan ada",
        "Harga masih wajar dibanding unit pembanding",
    ],
    "Fisik, Mesin & Uji Jalan": [
        "Mesin mudah menyala saat kondisi masih dingin",
        "Tidak ada rembesan oli di mesin maupun sokbreker",
        "Ban, rem depan-belakang, dan rantai/CVT layak pakai",
        "Lampu utama, sein, klakson, dan spidometer normal",
    ],
}
