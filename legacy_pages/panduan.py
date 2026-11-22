import streamlit as st

LANGKAH = [
    {
        "no": "01",
        "icon": "💰",
        "judul": "Hitung seluruh biaya",
        "isi": "Jangan hanya hitung harga motor. Tambahkan biaya balik nama, pajak tahunan, helm, asuransi, dan servis awal.",
        "tips": [
            "Biaya balik nama: sekitar Rp 200.000–500.000",
            "Pajak tahunan: 1–2% dari nilai kendaraan",
            "Helm SNI: minimal Rp 150.000",
            "Dana servis awal: Rp 200.000–500.000",
        ]
    },
    {
        "no": "02",
        "icon": "📋",
        "judul": "Cek riwayat motor",
        "isi": "Cocokkan nomor rangka dan mesin dengan STNK dan BPKB. Minta buku servis jika ada. Cek pajak online.",
        "tips": [
            "Nomor rangka: di dekat setang atau bodi kiri",
            "Nomor mesin: di blok mesin sebelah kiri",
            "Cek pajak online di website Samsat daerah",
            "Minta buku servis berkala",
        ]
    },
    {
        "no": "03",
        "icon": "🔧",
        "judul": "Periksa kondisi fisik",
        "isi": "Nyalakan mesin saat dingin. Cek rem, ban, rantai, dan oli. Kalau bisa, ajak mekanik.",
        "tips": [
            "Mesin saat dingin harus mudah hidup",
            "Oli hitam pekat = jarang ganti",
            "Rem harus pakem dan tidak bunyi",
            "Rantai kendur berlebih = perlu ganti",
        ]
    },
    {
        "no": "04",
        "icon": "🤝",
        "judul": "Transaksi yang aman",
        "isi": "Bertemu langsung di tempat aman. Buat kwitansi bermaterai. Pastikan semua kunci diserahkan.",
        "tips": [
            "Jangan transfer uang tanpa lihat motor langsung",
            "Kwitansi bermaterai Rp 10.000",
            "Minta semua kunci (master, cadangan, stang)",
            "Nama di BPKB harus sama dengan penjual",
        ]
    },
    {
        "no": "05",
        "icon": "🛡️",
        "judul": "Urusan setelah beli",
        "isi": "Balik nama dalam 30 hari. Servis awal dan ganti oli. Daftar asuransi kendaraan.",
        "tips": [
            "Ganti oli mesin dan filter",
            "Balik nama di kantor Samsat terdekat",
            "Perpanjang atau aktifkan asuransi TLO",
            "Simpan semua dokumen di tempat aman",
        ]
    },
    {
        "no": "06",
        "icon": "⚠️",
        "judul": "Hindari yang bermasalah",
        "isi": "Waspadai motor bodong atau bekas kecelakaan. Harga terlalu murah dari pasaran itu tanda peringatan.",
        "tips": [
            "Nomor rangka atau mesin dipahat ulang: hindari",
            "Harga terlalu murah: curiga",
            "Penjual buru-buru: waspada",
            "Tidak ada BPKB: pertimbangkan ulang",
        ]
    },
]

CHECKLIST = [
    "STNK berlaku dan sesuai nomor rangka/mesin",
    "BPKB asli tersedia atas nama penjual",
    "Mesin bisa dinyalakan saat dingin",
    "Tidak ada kebocoran oli",
    "Rem depan dan belakang berfungsi baik",
    "Lampu, sein, klakson semua hidup",
    "Rantai tidak terlalu kendur",
    "Ban tidak botak atau retak",
    "Nomor rangka dan mesin tidak dimodifikasi",
    "Pajak kendaraan aktif",
    "Harga sesuai pasaran",
    "Ada kwitansi bermaterai",
]


def show_panduan():
    st.markdown("""
    <div style="padding:24px 48px 0;">
        <div style="font-size:24px;font-weight:700;color:#1a1a1a;margin-bottom:4px;">Panduan Membeli Motor Bekas</div>
        <div style="font-size:14px;color:#888;">Sebelum pakai tabungan, periksa kondisi motornya dulu — bukan cuma harganya.</div>
    </div>
    """, unsafe_allow_html=True)

    # banner hijau
    st.markdown("""
    <div class="banner-hijau">
        <div class="banner-judul">Mulai dari yang kecil. Hitung semua biayanya.</div>
        <div class="banner-sub">
            Untuk harian di kota, motor kecil sudah cukup. Sisihkan anggaran untuk helm,
            asuransi, dan servis awal.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # langkah-langkah
    st.markdown('<div style="padding:0 48px;">', unsafe_allow_html=True)

    for i in range(0, len(LANGKAH), 3):
        grup = LANGKAH[i:i+3]
        cols = st.columns(len(grup), gap="medium")

        for j, langkah in enumerate(grup):
            with cols[j]:
                st.markdown(f"""
                <div class="panduan-card">
                    <div class="panduan-num">{langkah['no']}</div>
                    <div style="font-size:28px;margin-bottom:10px;">{langkah['icon']}</div>
                    <div class="panduan-judul">{langkah['judul']}</div>
                    <div class="panduan-teks">{langkah['isi']}</div>
                </div>
                """, unsafe_allow_html=True)

                with st.expander(f"Tips {langkah['no']}"):
                    for t in langkah["tips"]:
                        st.markdown(f"• {t}")

    st.markdown('</div>', unsafe_allow_html=True)

    # checklist
    st.markdown('<div style="padding:16px 48px 48px;">', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("**Checklist Sebelum Beli**")
    st.caption("Centang semua poin ini sebelum memutuskan membeli.")

    selesai = 0
    kol_a, kol_b = st.columns(2)
    for idx, item in enumerate(CHECKLIST):
        kol = kol_a if idx % 2 == 0 else kol_b
        if kol.checkbox(item, key=f"cl_{idx}"):
            selesai += 1

    persen = int(selesai / len(CHECKLIST) * 100)
    st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)

    if selesai == len(CHECKLIST):
        st.success(f"Semua {len(CHECKLIST)} poin selesai. Siap beli!")
    elif selesai >= 8:
        st.warning(f"{selesai}/{len(CHECKLIST)} poin ({persen}%) — hampir siap, cek yang belum.")
    else:
        st.info(f"{selesai}/{len(CHECKLIST)} poin ({persen}%) — lanjutkan pemeriksaan.")

    st.progress(persen / 100)
    st.markdown('</div>', unsafe_allow_html=True)
