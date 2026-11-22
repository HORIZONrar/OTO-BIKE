import streamlit as st
from utils.data_loader import format_rupiah


def show_prediksi(df):
    st.markdown("""
    <div style="padding:24px 48px 0;">
        <div style="font-size:24px;font-weight:700;color:#1a1a1a;margin-bottom:4px;">Prediksi Harga Motor</div>
        <div style="font-size:14px;color:#888;">
            Masukkan spesifikasi motor, lalu lihat estimasi harga menggunakan model Machine Learning.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div style="height:16px"></div>', unsafe_allow_html=True)

    kol_form, kol_hasil = st.columns([1.2, 1], gap="large")

    with kol_form:
        st.markdown("**Spesifikasi Motor**")

        merek_list = sorted(df["brand"].unique().tolist())
        merek = st.selectbox("Merek", merek_list)

        tahun_list = sorted(df["year"].unique().tolist(), reverse=True)
        tahun = st.selectbox("Tahun", tahun_list)

        km = st.number_input("Kilometer (km)", min_value=0, max_value=500_000, value=20_000, step=1_000)

        pemilik = st.selectbox("Kepemilikan", [
            "1st owner", "2nd owner", "3rd owner", "4th owner & above"
        ], format_func=lambda x: {
            "1st owner": "Pemilik ke-1",
            "2nd owner": "Pemilik ke-2",
            "3rd owner": "Pemilik ke-3",
            "4th owner & above": "Pemilik ke-4+",
        }.get(x, x))

        penjual = st.selectbox("Tipe Penjual", [
            "Individual", "Dealer", "Trustmark Dealer"
        ], format_func=lambda x: {
            "Individual": "Perorangan",
            "Dealer": "Dealer",
            "Trustmark Dealer": "Dealer Resmi",
        }.get(x, x))

        # estimasi harga baru dari dataset
        ref = df[(df["brand"] == merek) & (df["year"] == tahun)]
        default_ex = int(ref["ex_showroom_price"].median()) if not ref.empty else int(df["ex_showroom_price"].median())

        ex_showroom = st.number_input(
            "Harga baru ex-showroom (INR)",
            min_value=0, max_value=1_000_000,
            value=default_ex, step=1_000,
            help="Harga beli baru dari dealer dalam INR (sesuai dataset asli)"
        )

        btn = st.button("Prediksi Harga", use_container_width=True)

    with kol_hasil:
        st.markdown("**Hasil Prediksi**")

        if btn:
            # coba load model
            try:
                from utils.predictor import prediksi_harga
                hasil = prediksi_harga(tahun, km, penjual, pemilik, float(ex_showroom))

                harga   = int(hasil["prediksi_idr"])
                h_min   = int(hasil["min_idr"])
                h_max   = int(hasil["max_idr"])

                st.markdown(f"""
                <div style="background:linear-gradient(135deg,#2d5a27,#3d7a35);color:#fff;
                            border-radius:16px;padding:32px;text-align:center;">
                    <div style="font-size:13px;opacity:0.8;margin-bottom:8px;">Estimasi Harga Jual</div>
                    <div style="font-size:36px;font-weight:800;letter-spacing:-1px;">{format_rupiah(harga)}</div>
                    <div style="font-size:13px;opacity:0.7;margin-top:8px;">
                        Kisaran: {format_rupiah(h_min)} – {format_rupiah(h_max)}
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)
                c1, c2 = st.columns(2)
                c1.metric("Tahun", tahun, delta=f"{2024 - tahun} tahun lalu")
                c2.metric("Kilometer", f"{km:,} km")

            except Exception as e:
                # fallback: pakai data historis
                serupa = df[
                    (df["brand"] == merek) &
                    (df["year"].between(tahun - 1, tahun + 1)) &
                    (df["km_driven"].between(max(0, km - 15000), km + 15000))
                ]

                if not serupa.empty:
                    median_h = int(serupa["harga_jual_idr"].median())
                    st.warning(f"Model tidak tersedia ({e}). Pakai data historis sebagai referensi.")
                    st.markdown(f"""
                    <div style="background:#2d5a27;color:#fff;border-radius:16px;
                                padding:28px;text-align:center;">
                        <div style="font-size:13px;opacity:0.8;margin-bottom:8px;">Estimasi dari data historis</div>
                        <div style="font-size:32px;font-weight:800;">{format_rupiah(median_h)}</div>
                        <div style="font-size:12px;opacity:0.7;margin-top:8px;">Dari {len(serupa)} motor serupa</div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error("Tidak ada data serupa dan model tidak bisa dimuat.")
        else:
            st.info("Isi form di kiri lalu klik tombol Prediksi.")

        # tabel referensi
        st.markdown("---")
        st.markdown(f"**Referensi harga {merek} di dataset**")
        tabel = df[df["brand"] == merek][["name","year","km_driven","harga_jual_idr","owner_label"]].sort_values("year", ascending=False).head(8)
        tabel = tabel.rename(columns={"name":"Nama","year":"Tahun","km_driven":"KM","harga_jual_idr":"Harga (IDR est.)","owner_label":"Pemilik"})
        tabel["Harga (IDR est.)"] = tabel["Harga (IDR est.)"].apply(format_rupiah)
        tabel["KM"] = tabel["KM"].apply(lambda x: f"{int(x):,}")
        st.dataframe(tabel, use_container_width=True, hide_index=True)
