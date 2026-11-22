import streamlit as st
from utils.data_loader import format_rupiah


def show_perbandingan(df):
    st.markdown("""
    <div style="padding:24px 48px 0;">
        <div style="font-size:24px;font-weight:700;color:#1a1a1a;margin-bottom:4px;">Bandingkan Motor</div>
        <div style="font-size:14px;color:#888;">Pilih 2–4 motor untuk dibandingkan.</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)

    # filter dulu
    kf1, kf2, kf3 = st.columns(3)
    with kf1:
        merek = st.multiselect("Filter merek", sorted(df["brand"].unique()), placeholder="Semua merek")
    with kf2:
        harga_maks = st.number_input("Harga maks (IDR)", min_value=0, max_value=200_000_000, value=50_000_000, step=1_000_000)
    with kf3:
        tahun_min = st.number_input("Tahun minimal", min_value=int(df["year"].min()), max_value=int(df["year"].max()), value=2015)

    data = df.copy()
    if merek:
        data = data[data["brand"].isin(merek)]
    data = data[(data["harga_jual_idr"] <= harga_maks) & (data["year"] >= tahun_min)]

    if len(data) < 2:
        st.warning("Terlalu sedikit motor — coba perluas filter.")
        return

    # label unik untuk pilih motor
    data = data.copy()
    data["_label"] = data.apply(lambda r: f"{r['name']} ({int(r['year'])}) · {format_rupiah(r['harga_jual_idr'])}", axis=1)

    st.markdown("---")
    default = data["_label"].tolist()[:3]
    pilihan = st.multiselect("Pilih motor (2–4):", data["_label"].tolist(), default=default, max_selections=4)

    if len(pilihan) < 2:
        st.info("Pilih minimal 2 motor.")
        return

    dipilih = data[data["_label"].isin(pilihan)].drop_duplicates("_label")

    st.markdown("---")
    st.markdown("**Perbandingan Spesifikasi**")

    baris = [
        ("Nama Motor",           "name",           "teks"),
        ("Tahun",                "year",            "int"),
        ("Harga Jual (IDR est.)","harga_jual_idr",  "rupiah"),
        ("Harga Baru (IDR est.)","harga_baru_idr",  "rupiah"),
        ("KM Ditempuh",          "km_driven",       "km"),
        ("Pemilik",              "owner_label",     "teks"),
        ("Penjual",              "seller_type",     "teks"),
        ("Usia Motor",           "usia_motor",      "tahun"),
    ]

    n = len(dipilih)
    header = st.columns([1.5] + [1] * n)
    header[0].markdown("**Kriteria**")
    for i, (_, r) in enumerate(dipilih.iterrows()):
        header[i+1].markdown(f"**{r['brand']}**")

    st.markdown('<hr style="margin:4px 0 8px;border:none;border-top:2px solid #e0d9cc;">', unsafe_allow_html=True)

    for label, col, fmt in baris:
        baris_col = st.columns([1.5] + [1] * n)
        baris_col[0].markdown(f"<span style='font-size:13px;color:#888;'>{label}</span>", unsafe_allow_html=True)

        vals = []
        for _, motor in dipilih.iterrows():
            v = motor.get(col, "N/A")
            if fmt == "rupiah":
                tampil = format_rupiah(int(v)) if v and v > 0 else "N/A"
            elif fmt == "km":
                tampil = f"{int(v):,} km"
            elif fmt == "int":
                tampil = str(int(v))
            elif fmt == "tahun":
                tampil = f"{int(v)} tahun"
            else:
                tampil = str(v)
            vals.append((tampil, v))

        for i, (tampil, raw) in enumerate(vals):
            if fmt in ("rupiah", "km") and all(isinstance(v[1], (int, float)) for v in vals):
                terbaik = raw == min(v[1] for v in vals)
            elif fmt == "int" and col == "year":
                terbaik = raw == max(v[1] for v in vals)
            else:
                terbaik = False

            warna  = "#2d5a27" if terbaik else "#1a1a1a"
            tebal  = "700" if terbaik else "400"
            baris_col[i+1].markdown(
                f"<span style='font-size:13px;color:{warna};font-weight:{tebal};'>{tampil}</span>",
                unsafe_allow_html=True
            )

        st.markdown('<hr style="margin:2px 0;border:none;border-top:1px solid #f0ebe2;">', unsafe_allow_html=True)

    st.markdown("<span style='font-size:12px;color:#aaa;'>Angka <span style='color:#2d5a27;'>hijau</span> = nilai terbaik pada baris tersebut.</span>", unsafe_allow_html=True)

    # ekspor
    st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)
    csv_col = ["name","year","harga_jual_idr","km_driven","owner_label","seller_type"]
    df_exp  = dipilih[csv_col].copy()
    df_exp.columns = ["Nama","Tahun","Harga (IDR est.)","KM","Pemilik","Penjual"]
    st.download_button("⬇ Unduh hasil (.csv)", df_exp.to_csv(index=False).encode(), "perbandingan.csv", "text/csv")
