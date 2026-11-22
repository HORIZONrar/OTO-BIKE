import streamlit as st
import pandas as pd
from utils.data_loader import format_rupiah
from utils.saw import hitung_saw


def badge_motor(rank):
    if rank == 0:   return "PALING SESUAI", "badge-top"
    elif rank == 1: return "PRAKTIS & EFISIEN", "badge-praktis"
    elif rank == 2: return "LEBIH SERBAGUNA", "badge-serbaguna"
    else:           return "REKOMENDASI", "badge-biasa"


def emoji_motor(nama):
    n = nama.lower()
    if any(k in n for k in ["activa", "dio", "navi", "access", "jupiter", "beat", "vario"]):
        return "🛵"
    if any(k in n for k in ["bullet", "classic", "thunderbird", "jawa"]):
        return "🏍️"
    if any(k in n for k in ["r15", "r3", "cbr", "duke", "ns", "pulsar"]):
        return "🏎️"
    return "🏍️"


def teks_alasan(row, budget):
    harga  = row["harga_jual_idr"]
    km     = row["km_driven"]
    tahun  = row["year"]
    owner  = str(row.get("owner_label", row.get("owner", "")))
    brand  = row["brand"]

    parts = []
    if harga <= budget:
        parts.append(f"harga di bawah bujet, hemat {format_rupiah(budget - harga)}")
    if km < 20000:
        parts.append("kilometer rendah, kondisi masih bagus")
    elif km < 40000:
        parts.append("kilometer wajar untuk usianya")
    if tahun >= 2019:
        parts.append("tahun muda, fitur lebih modern")
    if "1st" in owner:
        parts.append("pemilik pertama")

    if not parts:
        parts.append(f"motor {brand} dengan nilai SAW terbaik")

    alasan = "; ".join(parts[:2]).capitalize() + "."

    catatan = ""
    if km >= 50000:
        catatan = "Kilometer tinggi — cek kondisi mesin dulu."
    elif tahun <= 2015:
        catatan = "Motor cukup tua — siapkan anggaran servis."
    elif "2nd" in owner or "3rd" in owner:
        catatan = "Riwayat pemilik sebelumnya perlu dikonfirmasi."
    else:
        catatan = "Pastikan dokumen STNK dan BPKB lengkap."

    return alasan, catatan


def kartu_html(row, rank, budget):
    badge_label, badge_cls = badge_motor(rank)
    em      = emoji_motor(row["name"])
    alasan, catatan = teks_alasan(row, budget)
    harga   = row["harga_jual_idr"]
    harga_b = row["harga_baru_idr"]
    skor    = row.get("skor_saw", 0)

    if harga <= budget:
        selisih_teks = f"{format_rupiah(budget - harga)} di bawah bujet"
        selisih_cls  = "harga-hemat"
    else:
        selisih_teks = f"{format_rupiah(harga - budget)} di atas bujet"
        selisih_cls  = "harga-mahal"

    harga_baru_teks = format_rupiah(harga_b) if harga_b > 0 else "N/A"
    catatan_html = f'<div class="alasan-judul" style="color:#c62828;">Pertimbangan</div><div class="alasan-teks">{catatan}</div>' if catatan else ""

    return f"""
<div class="kartu">
    <div class="kartu-badge {badge_cls}">{badge_label}</div>
    <div class="kartu-gambar">{em}</div>
    <div class="kartu-body">
        <div class="kartu-nama">{row['name']}</div>
        <div class="kartu-sub">{int(row['year'])} · {int(row['km_driven']):,} km · {row.get('owner_label', row['owner'])}</div>
        <div class="kartu-harga">{format_rupiah(harga)}</div>
        <div class="kartu-est">Estimasi IDR</div>
        <div class="{selisih_cls}">{selisih_teks}</div>
        <div class="spek-grid">
            <div><div class="spek-label">Harga baru</div><div class="spek-val">{harga_baru_teks}</div></div>
            <div><div class="spek-label">Tahun</div><div class="spek-val">{int(row['year'])}</div></div>
            <div><div class="spek-label">KM</div><div class="spek-val">{int(row['km_driven']):,} km</div></div>
            <div><div class="spek-label">Penjual</div><div class="spek-val">{row.get('seller_type','Individual')}</div></div>
        </div>
        <div class="alasan-judul">Alasan cocok</div>
        <div class="alasan-teks">{alasan}</div>
        {catatan_html}
        <div class="skor-badge">Skor SAW: {skor:.3f}</div>
    </div>
</div>"""


def show_rekomendasi(df):
    st.markdown("""
    <div style="padding:24px 48px 0;display:flex;justify-content:space-between;align-items:center;">
        <div style="font-size:24px;font-weight:700;color:#1a1a1a;">Cari Motor yang Pas</div>
        <div style="font-size:13px;color:#888;">
            <b>01 Kriteria</b> &nbsp;/&nbsp; 02 Bandingkan &nbsp;/&nbsp; 03 Cek & beli
        </div>
    </div>
    """, unsafe_allow_html=True)

    kol_filter, kol_kartu = st.columns([1, 3.5], gap="medium")

    with kol_filter:
        st.markdown('<div style="height:16px"></div>', unsafe_allow_html=True)

        with st.container():
            st.markdown("**Kriteriamu**")
            st.caption("Atur filter dan bobot SAW")

            st.markdown("**Harga maks**")
            budget = st.select_slider(
                "budget",
                options=[5_000_000, 10_000_000, 15_000_000, 20_000_000,
                         25_000_000, 30_000_000, 40_000_000, 50_000_000, 100_000_000],
                value=25_000_000,
                format_func=lambda x: f"Rp {x:,.0f}".replace(",", "."),
                label_visibility="collapsed",
            )

            st.markdown("**Tahun**")
            thn_min = int(df["year"].min())
            thn_max = int(df["year"].max())
            tahun_range = st.select_slider(
                "tahun",
                options=list(range(thn_min, thn_max + 1)),
                value=(2015, thn_max),
                label_visibility="collapsed",
            )

            st.markdown("**KM maks**")
            maks_km = st.select_slider(
                "km",
                options=[10_000, 20_000, 30_000, 40_000, 50_000, 75_000, 100_000],
                value=50_000,
                format_func=lambda x: f"{x:,} km",
                label_visibility="collapsed",
            )

            st.markdown("**Pemilik**")
            filter_pemilik = st.selectbox(
                "pemilik",
                ["Semua", "Maks. 1 pemilik", "Maks. 2 pemilik", "Maks. 3 pemilik"],
                label_visibility="collapsed",
            )

            st.markdown("---")
            st.caption("Bobot SAW (otomatis dinormalisasi)")
            w_harga   = st.slider("Harga",   0, 10, 4)
            w_tahun   = st.slider("Tahun",   0, 10, 3)
            w_km      = st.slider("KM",      0, 10, 2)
            w_pemilik = st.slider("Pemilik", 0, 10, 1)

    with kol_kartu:
        # filter data
        data = df[
            (df["harga_jual_idr"] <= budget) &
            (df["year"].between(tahun_range[0], tahun_range[1])) &
            (df["km_driven"] <= maks_km)
        ].copy()

        if filter_pemilik == "Maks. 1 pemilik":
            data = data[data["owner"] == "1st owner"]
        elif filter_pemilik == "Maks. 2 pemilik":
            data = data[data["owner"].isin(["1st owner", "2nd owner"])]
        elif filter_pemilik == "Maks. 3 pemilik":
            data = data[data["owner"].isin(["1st owner", "2nd owner", "3rd owner"])]

        if data.empty:
            st.warning("Tidak ada motor yang sesuai filter. Coba perluas kriteria.")
            return

        hasil = hitung_saw(data, w_harga, w_tahun, w_km, w_pemilik, top_n=9)

        st.markdown(f"""
        <div class="info-box">
            Data dari dataset · {len(data):,} motor cocok · Harga estimasi IDR
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"**Top {len(hasil)} Rekomendasi** &nbsp;·&nbsp; <span style='color:#888;font-size:13px;'>Skor SAW tertinggi ↓</span>", unsafe_allow_html=True)

        # render kartu 3 kolom
        for i in range(0, len(hasil), 3):
            baris = hasil.iloc[i:i+3]
            cols  = st.columns(3, gap="small")
            for j, (_, row) in enumerate(baris.iterrows()):
                with cols[j]:
                    st.markdown(kartu_html(row, i + j, budget), unsafe_allow_html=True)

        st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)
        with st.expander("Statistik hasil"):
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Motor cocok", f"{len(data):,}")
            m2.metric("Harga rata-rata", format_rupiah(int(data["harga_jual_idr"].mean())))
            m3.metric("KM rata-rata", f"{int(data['km_driven'].mean()):,}")
            m4.metric("Tahun termuda", int(data["year"].max()))
