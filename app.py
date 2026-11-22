from pathlib import Path
from html import escape
import pandas as pd
import streamlit as st
from utils.data_loader import load_data, filter_data, money
from utils.styles import CSS
from utils.components import card_html, illustration, GUIDES

st.set_page_config(page_title="Oto-Bike | Temukan motor yang pas", page_icon="🏍️", layout="wide", initial_sidebar_state="collapsed")
st.markdown(CSS, unsafe_allow_html=True)
ROOT = Path(__file__).resolve().parent

@st.cache_data(show_spinner=False)
def read_data(modified):
    return load_data()

try:
    df = read_data((ROOT / "BIKE_DETAILS.csv").stat().st_mtime_ns)
    if df.empty:
        raise ValueError("Dataset tidak memiliki baris motor yang valid.")
except (OSError, ValueError) as exc:
    st.error(f"Dataset belum dapat dibaca: {exc}")
    st.stop()

st.session_state.setdefault("view", "Cari motor")
st.session_state.setdefault("saved", [])
st.session_state.setdefault("page", 0)

def navigate(view):
    st.session_state.view = view

def toggle_save(bike_id):
    saved = st.session_state.saved
    if bike_id in saved:
        saved.remove(bike_id)
    else:
        saved.append(bike_id)

def reset_filters():
    for key in ["brand", "budget", "years", "km", "owner", "query", "showroom", "budget_display", "applied"]:
        st.session_state.pop(key, None)
    for key in list(st.session_state):
        if key.startswith("budget_"):
            del st.session_state[key]
    st.session_state.page = 0

with st.container(key="nav"):
    logo, n1, n2, n3 = st.columns([5, 1.2, 1.6, 1.4])
    logo.markdown('<div class="brand">Oto<span>-Bike</span></div>', unsafe_allow_html=True)
    n1.button("Cari motor", on_click=navigate, args=("Cari motor",), width="stretch", type="primary" if st.session_state.view == "Cari motor" else "secondary")
    n2.button("Panduan membeli", on_click=navigate, args=("Panduan membeli",), width="stretch", type="primary" if st.session_state.view == "Panduan membeli" else "secondary")
    n3.button(f"Tersimpan ({len(st.session_state.saved)})", on_click=navigate, args=("Tersimpan",), width="stretch", type="primary" if st.session_state.view == "Tersimpan" else "secondary")


# Currency is explicit: the original app treated these source prices as INR.
# Keep source units by default; optional IDR is a user-controlled simulation.
with st.sidebar:
    st.subheader("Pengaturan harga")
    currency = st.selectbox("Tampilan mata uang", ["IDR · simulasi konversi", "INR · harga sumber"])
    rate_input = st.number_input("Kurs simulasi (Rp per INR)", min_value=1.0, value=180.0, step=1.0)
    st.caption("Kurs simulasi bukan kurs terkini. CSV tidak menyertakan metadata mata uang; INR mengikuti asumsi proyek awal.")
    st.button("Prediksi harga", on_click=navigate, args=("Prediksi harga",))
rate = rate_input if currency.startswith("IDR") else None

def guide():
    with st.container(key="guide"):
        st.markdown("## Motor yang cocok baru langkah awal.")
        st.caption("Sebelum memakai tabunganmu, periksa kondisi motornya — bukan hanya harganya.")
        for column, (title, detail) in zip(st.columns(3), GUIDES):
            column.markdown(f'<div class="guide-card"><h3>{title}</h3><p>{detail}</p></div>', unsafe_allow_html=True)

def cards(data, prefix, budget=None):
    for offset in range(0, len(data), 3):
        for column, (_, row) in zip(st.columns(3, gap="medium"), data.iloc[offset:offset + 3].iterrows()):
            with column, st.container(key=f"card_{prefix}_{row.id}"):
                st.markdown(card_html(row, rate, budget), unsafe_allow_html=True)
                saved = row.id in st.session_state.saved
                st.button("Hapus dari tersimpan" if saved else "Simpan untuk dibandingkan", key=f"save_{prefix}_{row.id}", on_click=toggle_save, args=(row.id,), width="stretch")
                with st.expander("Detail catatan"):
                    st.caption("Cocokkan angka odometer dengan riwayat perawatan saat memeriksa unit.")
                    st.write(f"Penjual: {row.seller_type}")
                    st.caption(f"Baris sumber CSV: {int(row.id) + 2}. Harga baru adalah ex-showroom, bukan harga pembelian pemilik sebelumnya.")
                    if pd.isna(row.ex_showroom_price):
                        st.caption("Harga ex-showroom tidak tercatat dalam dataset.")

view = st.session_state.view
if view == "Cari motor":
    st.markdown(f"""
    <section class="intro">
      <div class="intro-copy">
        <h1>Ke kampus setiap hari.<br>Pilih motor yang pas.</h1>
        <p>Temukan motor bekas sesuai bujetmu. Bandingkan harga, tahun, dan jarak tempuh sebelum membeli.</p>
        <a class="budget-link" href="#temukan-motor-yang-pas">Tentukan bujetmu ↓</a>
      </div>
      <figure><img src="data:image/jpeg;base64,{illustration('klasik')}" alt="Ilustrasi motor klasik hijau dilihat dari samping"></figure>
    </section>""", unsafe_allow_html=True)
    st.markdown("## Temukan motor yang pas")
    left, right = st.columns([1, 3.4], gap="large")
    default = dict(brand="Semua merek", budget=25_000_000 / 180, years=(int(df.year.min()), int(df.year.max())), km=int(df.km_driven.max()), owner="Semua kepemilikan", query="", showroom=None)
    form_defaults = st.session_state.get("applied", default)
    with left:
        with st.form("filters"):
            st.markdown("### Kriteriamu")
            showroom_choices = [None, 50000, 100000, 150000, 250000]
            showroom = st.selectbox("Harga baru (ex-showroom)", showroom_choices,
                index=showroom_choices.index(form_defaults.get("showroom")),
                format_func=lambda x: "Semua harga" if x is None else "Maks. " + money(x, rate), key="showroom")
            if default["years"][0] < default["years"][1]:
                years = st.slider("Tahun", *default["years"], value=form_defaults["years"], key="years")
            else:
                years = default["years"]
            unit = "Rp" if rate else "INR"
            factor = rate or 1
            budget_display = st.number_input(f"Bujet maksimum ({unit})", min_value=0.0,
                value=float(round(form_defaults["budget"] * factor, 2)), step=5000.0 * factor,
                key=f"budget_{factor}", format="%.2f")
            budget = budget_display / factor
            owners = ["Semua kepemilikan"] + sorted(df.owner_label.unique())
            owner = st.selectbox("Kepemilikan", owners, index=owners.index(form_defaults["owner"]), key="owner")
            km = st.number_input("Jarak tempuh maksimum (km)", min_value=0, value=form_defaults["km"], step=1000, key="km")
            with st.expander("Cari merek atau model"):
                query = st.text_input("Nama motor", value=form_defaults.get("query", ""), placeholder="Contoh: Honda Dio", key="query")
                brands = ["Semua merek"] + sorted(df.brand.unique())
                brand = st.selectbox("Merek", brands, index=brands.index(form_defaults["brand"]), key="brand")
            submitted = st.form_submit_button("Perbarui hasil", type="primary", width="stretch")
        st.button("Atur ulang filter", on_click=reset_filters, width="stretch")
    if submitted:
        st.session_state.applied = dict(brand=brand, budget=budget, years=years, km=km, owner=owner, query=query, showroom=showroom)
        st.session_state.page = 0
    filtered = filter_data(df, **st.session_state.get("applied", default))
    with right:
        st.markdown('<div class="notice">Data historis · Gambar ilustrasi. ' + (f"Harga simulasi menggunakan Rp{rate:g} per INR." if rate else "Harga ditampilkan dalam INR.") + "</div>", unsafe_allow_html=True)
        title, ordering = st.columns([1.3, 1])
        title.markdown(f"### {len(filtered):,} motor ditemukan".replace(",", "."))
        active = st.session_state.get("applied", default)
        chips = []
        if active.get("query", "").strip():
            chips.append('Pencarian: ' + active["query"])
        if active["brand"] != default["brand"]:
            chips.append(active["brand"])
        if active.get("showroom") is not None:
            chips.append("Harga baru maks. " + money(active["showroom"], rate))
        if active["budget"] != default["budget"]:
            chips.append("Maks. " + money(active["budget"], rate))
        if active["years"] != default["years"]:
            chips.append(f'{active["years"][0]}–{active["years"][1]}')
        if active["km"] != default["km"]:
            chips.append(f'Maks. {active["km"]:,} km')
        if active["owner"] != default["owner"]:
            chips.append(active["owner"])
        if chips:
            st.markdown('<div class="filter-chips">' + ''.join(f'<span>{escape(c)}</span>' for c in chips) + '</div>', unsafe_allow_html=True)
        order = ordering.selectbox("Urutkan hasil", ["Tahun terbaru", "Harga terendah", "Jarak terendah"], label_visibility="visible", key="order", on_change=lambda: st.session_state.update(page=0))
        column, ascending = {"Tahun terbaru": ("year", False), "Harga terendah": ("selling_price", True), "Jarak terendah": ("km_driven", True)}[order]
        filtered = filtered.sort_values([column, "id"], ascending=[ascending, True], kind="stable")
        if filtered.empty:
            st.info("Belum ada motor yang sesuai. Naikkan bujet atau longgarkan filter, lalu perbarui hasil.")
        else:
            st.caption(f"Harga mulai {money(filtered.selling_price.min(), rate)} · Tahun {int(filtered.year.min())}–{int(filtered.year.max())}")
            pages = (len(filtered) + 2) // 3
            st.session_state.page = min(st.session_state.page, pages - 1)
            page = st.session_state.page
            cards(filtered.iloc[page * 3:(page + 1) * 3], "search", active["budget"])
            prev, info, nxt = st.columns([1, 2, 1])
            prev.button("Sebelumnya", disabled=page == 0, on_click=lambda: st.session_state.update(page=st.session_state.page - 1), width="stretch")
            info.caption(f"Halaman {page + 1} dari {pages} · Maksimal 3 motor per halaman")
            nxt.button("Berikutnya", disabled=page == pages - 1, on_click=lambda: st.session_state.update(page=st.session_state.page + 1), width="stretch")
        if st.session_state.saved:
            st.button(f"Bandingkan pilihan tersimpan ({len(st.session_state.saved)})", on_click=navigate, args=("Tersimpan",))
    guide()
elif view == "Tersimpan":
    st.title("Pilihan yang ingin kamu kenali.")
    st.caption("Tersimpan selama sesi ini. Bandingkan sampai tiga motor berdasarkan catatan dataset.")
    saved = df[df.id.isin(st.session_state.saved)]
    if saved.empty:
        st.info("Belum ada motor tersimpan. Buka Cari motor dan simpan pilihanmu.")
    else:
        labels = {row.id: f"{row['name']} · {int(row.year)} · baris {int(row.id) + 2}" for _, row in saved.iterrows()}
        selected = st.multiselect("Pilih motor untuk dibandingkan", saved.id.tolist(), default=saved.id.tolist()[:3], format_func=lambda value: labels[value], max_selections=3)
        if selected:
            comparison = saved.set_index("id").loc[selected]
            table = {}
            for index, row in comparison.iterrows():
                table[labels[index]] = {"Harga jual": money(row.selling_price, rate), "Harga baru (ex-showroom)": money(row.ex_showroom_price, rate), "Tahun": str(int(row.year)), "Jarak tempuh": f"{int(row.km_driven):,} km".replace(",", "."), "Kepemilikan": row.owner_label}
            st.dataframe(table, width="stretch")
            st.download_button("Unduh perbandingan CSV", pd.DataFrame(table).to_csv().encode("utf-8-sig"), file_name="oto-bike-perbandingan.csv", mime="text/csv")
            st.caption("Bandingkan harga, tahun, dan jarak tempuh secara terpisah. Tabel ini bukan penilaian kondisi atau peringkat SAW.")
        cards(saved, "saved")
elif view == "Panduan membeli":
    st.title("Beli dengan lebih yakin.")
    guide()
    st.subheader("Catatan saat melihat unit")
    st.session_state.setdefault("inspection", {})
    def remember_check(i):
        st.session_state.inspection[i] = st.session_state[f"check_{i}"]
    for i, item in enumerate(["Periksa identitas kendaraan dan dokumennya", "Minta riwayat servis dan kecelakaan", "Cek mesin dingin, rem, ban, lampu, dan kebocoran", "Ajak mekanik dan siapkan anggaran servis awal"]):
        st.checkbox(item, value=st.session_state.inspection.get(i, False), key=f"check_{i}", on_change=remember_check, args=(i,))
    done = sum(st.session_state.inspection.values())
    st.progress(done / 4, text=f"{done} dari 4 pemeriksaan ditandai selesai")
elif view == "Prediksi harga":
    st.title("Kenali harga sebelum membeli.")
    st.info("Prediksi harga disiapkan untuk tahap berikutnya. Model yang Anda berikan tetap disertakan dan belum digunakan untuk menghasilkan prediksi.")
    st.markdown("Integrasi akan memakai `joblib.load`, setelah skema fitur dan prapemrosesan model dikonfirmasi. Tidak ada pelatihan ulang.")
    st.caption("Rekomendasi SAW juga belum diaktifkan pada tahap UI ini.")

st.markdown('<footer class="footer"><strong>Oto-Bike</strong><span>Temukan yang pas. Beli dengan lebih yakin.<br>Proyek Data Mining & SPK · Data historis, bukan penawaran pasar saat ini.</span></footer>', unsafe_allow_html=True)
