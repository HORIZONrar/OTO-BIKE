from pathlib import Path
from html import escape
from urllib.parse import urlencode
import re
import pandas as pd
import streamlit as st
from utils.data_loader import comparable_bikes, load_data, filter_data, money
from utils.styles import CSS
from utils.predictor import PriceImputer, predict
from utils.saw import PROFILES, rank_bikes
from utils.components import card_html, photo_base64, GUIDES, model_photo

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
    if st.session_state.view == "Cari motor":
        st.session_state.catalog_order = st.session_state.get("order", "Tahun terbaru")
        if "priority" in st.session_state:
            st.session_state.catalog_priority = st.session_state.priority
    st.session_state.view = view

def toggle_save(bike_id):
    saved = st.session_state.saved
    if bike_id in saved:
        saved.remove(bike_id)
        st.toast("Motor dihapus dari Tersimpan.")
    else:
        saved.append(bike_id)
        st.toast("Motor ditambahkan ke Tersimpan.")

def search_changed():
    st.session_state.search_term = st.session_state.query
    st.session_state.page = 0


def reset_filters():
    for key in ["brand", "budget", "years", "km_text", "owner", "query", "search_term", "showroom", "budget_display", "applied"]:
        st.session_state.pop(key, None)
    for key in list(st.session_state):
        if key.startswith("budget_"):
            del st.session_state[key]
    st.session_state.page = 0

with st.container(key="nav"):
    logo, n1, n4, n2, n3 = st.columns([4, 1.2, 1.4, 1.6, 1.4])
    logo.markdown('<div class="brand">Oto<span>-Bike</span></div>', unsafe_allow_html=True)
    n1.button("Cari motor", on_click=navigate, args=("Cari motor",), width="stretch", type="primary" if st.session_state.view == "Cari motor" else "secondary")
    n2.button("Panduan membeli", on_click=navigate, args=("Panduan membeli",), width="stretch", type="primary" if st.session_state.view == "Panduan membeli" else "secondary")
    n3.button(f"Tersimpan ({len(st.session_state.saved)})", on_click=navigate, args=("Tersimpan",), width="stretch", type="primary" if st.session_state.view == "Tersimpan" else "secondary")


# The source dataset uses the original project's INR assumption.
rate = 180
n4.button("Jual motor", on_click=navigate, args=("Prediksi harga",), width="stretch", type="primary" if st.session_state.view == "Prediksi harga" else "secondary")


def parse_number(digits):
    digits = digits.strip()
    if not re.fullmatch(r"[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+", digits):
        return None
    return int(digits.replace(".", ""))


def parse_rupiah(text):
    return parse_number(text.strip().removeprefix("Rp"))


def format_filter_inputs():
    amount = parse_rupiah(st.session_state.budget_text)
    if amount is not None:
        st.session_state.budget_text = money(amount, 1)
    km = parse_number(st.session_state.km_text)
    if km is not None:
        st.session_state.km_text = f"{km:,}".replace(",", ".")


def jump_to_page():
    st.session_state.page = st.session_state.page_number - 1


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
                st.button("Hapus dari tersimpan" if saved else "Simpan untuk dibandingkan", icon=":material/bookmark_added:" if saved else ":material/bookmark_add:", key=f"save_{prefix}_{row.id}", on_click=toggle_save, args=(row.id,), width="stretch")
                with st.expander("Detail catatan"):
                    photo, photo_label = model_photo(row["name"])
                    if photo:
                        st.caption(f"Motor pada foto: {photo['model']}.")
                        st.caption(f"Foto oleh [{photo['author']}]({photo['source']}) · "
                                   f"[{photo['license']}]({photo['license_url']}). "
                                   "Ukuran foto disesuaikan untuk katalog.")
                    if photo_label != "Foto referensi model":
                        if photo and photo.get("reference_url"):
                            st.caption(f"[Lihat {row['name'].strip()} di situs rujukan]({photo['reference_url']})")
                        else:
                            search = urlencode({"tbm": "isch", "q": f"{row['name'].strip()} {int(row.year)} India"})
                            st.caption(f"[Cari foto varian dan tahun ini](https://www.google.com/search?{search})")
                    st.caption("Cocokkan angka odometer dengan riwayat perawatan saat memeriksa unit.")
                    st.write(f"Penjual: {row.seller_type}")
                    st.caption(f"Baris sumber CSV: {int(row.id) + 2}. Harga baru adalah ex-showroom, bukan harga pembelian pemilik sebelumnya.")
                    if pd.isna(row.ex_showroom_price):
                        st.caption("Harga ex-showroom tidak tercatat dalam dataset.")

view = st.session_state.view
if view == "Cari motor":
    hero_photo, _ = model_photo("Royal Enfield Thunderbird 350")
    st.markdown(f"""
    <section class="intro">
      <div class="intro-copy">
        <h1>Ke kampus setiap hari.<br>Pilih motor yang pas.</h1>
        <p>Temukan motor bekas sesuai bujetmu. Bandingkan harga, tahun, dan jarak tempuh sebelum membeli.</p>
        <a class="budget-link" href="#temukan-motor-yang-pas">Cari motor ↓</a>
      </div>
      <figure><img src="data:image/jpeg;base64,{photo_base64(hero_photo['asset'])}" alt="{escape(hero_photo['model'])}">
        <figcaption style="position:absolute;bottom:.5rem;right:.5rem;background:#fffffff0;padding:.15rem .5rem;border-radius:.5rem;font-size:.72rem">
          Foto <a href="{escape(hero_photo['source'])}">{escape(hero_photo['author'])}</a> ·
          <a href="{escape(hero_photo['license_url'])}">{escape(hero_photo['license'])}</a> · ukuran disesuaikan
        </figcaption></figure>
    </section>""", unsafe_allow_html=True)
    st.markdown("## Temukan motor yang pas")
    left, right = st.columns([1, 3.25], gap="medium")
    default = dict(brand="Semua merek", budget=25_000_000 / rate, years=(int(df.year.min()), int(df.year.max())), km=int(df.km_driven.max()), owner="Semua kepemilikan", query="", showroom=None)
    form_defaults = st.session_state.get("applied", default)
    st.session_state.setdefault("query", st.session_state.get("search_term", form_defaults.get("query", "")))
    query = st.text_input("Cari nama atau merek motor", key="query", placeholder="Misalnya Honda Dio atau Yamaha",
                          icon=":material/search:", on_change=search_changed)
    with left:
        with st.form("filters"):
            st.markdown("### Kriteriamu")
            showroom_choices = [None] + [amount / rate for amount in (5_000_000, 10_000_000, 15_000_000, 25_000_000, 50_000_000)]
            showroom = st.selectbox("Harga baru (ex-showroom)", showroom_choices,
                index=showroom_choices.index(form_defaults.get("showroom")) if form_defaults.get("showroom") in showroom_choices else 0,
                format_func=lambda x: "Semua harga" if x is None else "Maks. " + money(x, rate), key="showroom")
            if default["years"][0] < default["years"][1]:
                years = st.slider("Tahun", *default["years"], value=form_defaults["years"], key="years")
            else:
                years = default["years"]
            st.session_state.setdefault("budget_text", money(form_defaults["budget"], rate))
            budget_text = st.text_input("Bujet maksimum",
                key="budget_text", max_chars=22, placeholder="Rp25.000.000")
            budget_rp = parse_rupiah(budget_text)
            if budget_rp is None:
                st.error("Masukkan rupiah bulat, misalnya Rp8.500.000 atau 8500000.")
            owners = ["Semua kepemilikan"] + sorted(df.owner_label.unique())
            owner = st.selectbox("Kepemilikan", owners, index=owners.index(form_defaults["owner"]), key="owner")
            st.session_state.setdefault("km_text", f'{form_defaults["km"]:,}'.replace(",", "."))
            km_text = st.text_input("Jarak tempuh maksimum (km)", key="km_text", max_chars=20)
            km = parse_number(km_text)
            if km is None:
                st.error("Masukkan kilometer bulat, misalnya 30.000 atau 30000.")
            brands = ["Semua merek"] + sorted(df.brand.unique())
            brand = st.selectbox("Merek", brands, index=brands.index(form_defaults["brand"]), key="brand")
            submitted = st.form_submit_button("Perbarui hasil", type="primary", width="stretch", on_click=format_filter_inputs)
        st.button("Atur ulang filter", on_click=reset_filters, width="stretch")
    if submitted and budget_rp is not None and km is not None:
        budget = budget_rp / rate
        st.session_state.applied = dict(brand=brand, budget=budget, years=years, km=km, owner=owner, query=query, showroom=showroom)
        st.session_state.page = 0
    active = {**st.session_state.get("applied", default), "query": query}
    filtered = filter_data(df, **active)
    with right:
        st.caption("Harga dalam rupiah simulasi · Keterangan foto dan sumber tersedia di detail setiap kartu.")
        title, ordering = st.columns([1.3, 1])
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
            chips.append(f'Maks. {active["km"]:,} km'.replace(",", "."))
        if active["owner"] != default["owner"]:
            chips.append(active["owner"])
        if chips:
            st.markdown('<div class="filter-chips">' + ''.join(f'<span>{escape(c)}</span>' for c in chips) + '</div>', unsafe_allow_html=True)
        st.session_state.setdefault("order", st.session_state.get("catalog_order", "Tahun terbaru"))
        order = ordering.selectbox("Urutkan hasil", ["Tahun terbaru", "Harga terendah", "Jarak terendah", "Sesuai prioritas saya"], label_visibility="visible", key="order", on_change=lambda: st.session_state.update(page=0))
        if order == "Sesuai prioritas saya":
            st.session_state.setdefault("priority", st.session_state.get("catalog_priority", "Seimbang"))
            profile = st.selectbox("Prioritas rekomendasi", list(PROFILES), key="priority",
                on_change=lambda: st.session_state.update(page=0))
            filtered = rank_bikes(filtered, profile)
        else:
            column, ascending = {"Tahun terbaru": ("year", False), "Harga terendah": ("selling_price", True), "Jarak terendah": ("km_driven", True)}[order]
            filtered = filtered.sort_values([column, "id"], ascending=[ascending, True], kind="stable")
        title.markdown(f"### {len(filtered):,} motor ditemukan".replace(",", "."))
        if filtered.empty:
            st.info("Belum ada motor yang sesuai. Coba nama lain atau longgarkan filter.")
            st.button("Kembali ke pencarian awal", on_click=reset_filters)
        else:
            title.caption(f"Harga mulai {money(filtered.selling_price.min(), rate)} · Tahun {int(filtered.year.min())}–{int(filtered.year.max())}")
            pages = (len(filtered) + 2) // 3
            st.session_state.page = min(st.session_state.page, pages - 1)
            page = st.session_state.page
            cards(filtered.iloc[page * 3:(page + 1) * 3], "search", active["budget"])
            prev, info, nxt = st.columns([1, 2, 1], vertical_alignment="bottom")
            prev.button("Sebelumnya", disabled=page == 0, on_click=lambda: st.session_state.update(page=st.session_state.page - 1), width="stretch")
            st.session_state.page_number = page + 1
            info.number_input(f"Nomor halaman (1–{pages})", min_value=1, max_value=pages,
                              step=1, key="page_number", on_change=jump_to_page,
                              disabled=pages == 1, help="Ketik nomor tujuan lalu tekan Enter.")
            nxt.button("Berikutnya", disabled=page == pages - 1, on_click=lambda: st.session_state.update(page=st.session_state.page + 1), width="stretch")
        if st.session_state.saved:
            st.button(f"Bandingkan pilihan tersimpan ({len(st.session_state.saved)})", on_click=navigate, args=("Tersimpan",))
elif view == "Tersimpan":
    st.title("Pilihan yang ingin kamu kenali.")
    st.caption("Tersimpan selama sesi ini. Bandingkan sampai tiga motor berdasarkan catatan dataset.")
    saved = df[df.id.isin(st.session_state.saved)]
    if saved.empty:
        st.info("Belum ada motor tersimpan. Simpan motor dari hasil pencarian untuk membandingkannya di sini.")
        st.button("Jelajahi motor", on_click=navigate, args=("Cari motor",), type="primary")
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
    st.title("Taksir harga jual motormu")
    from sklearn import __version__ as sklearn_version
    if sklearn_version != "1.6.1":
        st.error(f"Model memakai scikit-learn 1.6.1. Aplikasi ini sedang memakai {sklearn_version}.")
        st.info("Di Windows, jalankan Jalankan-OtoBike.cmd dari folder proyek untuk membuka aplikasi dengan lingkungan yang sesuai.")
        st.stop()
    st.write("Isi data motormu untuk melihat estimasi harga, mengecek motor pembanding, dan menyiapkan draf iklan.")
    st.caption("Perhitungan memakai data historis India dan kurs simulasi Rp180 per INR. Harga pasar di daerahmu bisa berbeda.")
    with st.form("prediction"):
        name = st.selectbox("Model motor", sorted(df.name.unique()))
        l, r = st.columns(2)
        year = l.number_input("Tahun produksi", min_value=int(df.year.min()), max_value=int(df.year.max()), value=int(df.year.median()))
        km_input = r.text_input("Jarak tempuh (km)", value="30.000", max_chars=16)
        owners = dict(zip(df.owner, df.owner_label))
        owner = l.selectbox("Kepemilikan", list(owners), format_func=owners.get)
        seller_types = sorted(df.seller_type.dropna().unique(), key=lambda s: (s != "Individual", s))
        seller = r.selectbox("Jenis penjual", seller_types,
            format_func=lambda x: {"Individual":"Perorangan", "Dealer":"Dealer"}.get(x,x))
        new_price = st.text_input("Harga baru (opsional)", placeholder="Rp15.000.000", max_chars=22,
            help="Jika kosong, model memakai median dari data latih.")
        asking_price = st.text_input("Harga penawaran untuk draf iklan (opsional)", placeholder="Rp8.500.000",
                                     max_chars=22, help="Isi dengan harga yang ingin kamu pasang.")
        run = st.form_submit_button("Hitung estimasi", type="primary")
    if run:
        km = parse_number(km_input)
        price = parse_rupiah(new_price) if new_price.strip() else None
        asking = parse_rupiah(asking_price) if asking_price.strip() else None
        if km is None or (new_price.strip() and not price):
            st.error("Periksa kilometer dan harga baru. Gunakan bilangan bulat seperti 30.000 atau Rp15.000.000.")
        elif asking_price.strip() and not asking:
            st.error("Isi harga penawaran dengan rupiah bulat lebih dari nol, misalnya Rp8.500.000.")
        else:
            value = predict(name, year, seller, owner, km, price / rate if price else float("nan"))
            if 0 < value < float("inf"):
                st.metric("Estimasi harga jual", money(value, rate))
                st.caption(f"{name} · Tahun {year} · {km:,} km".replace(",", "."))
            else:
                st.warning("Model menghasilkan nilai di luar rentang harga yang masuk akal. Periksa kembali data unit.")
            st.subheader("Motor pembanding")
            st.caption("Catatan untuk model yang sama, diurutkan dari tahun terdekat lalu jarak tempuh terdekat.")
            similar = comparable_bikes(df, name, year, km)
            seller_labels = {"Individual": "Perorangan", "Dealer": "Dealer"}
            comparison = pd.DataFrame({
                "Model": similar.name, "Tahun": similar.year.astype(int).astype(str),
                "Jarak tempuh": similar.km_driven.map(lambda x: f"{x:,.0f} km".replace(",", ".")),
                "Kepemilikan": similar.owner_label, "Penjual": similar.seller_type.replace(seller_labels),
                "Harga tercatat (simulasi)": similar.selling_price.map(lambda x: money(x, rate)),
            })
            st.dataframe(comparison, hide_index=True, width="stretch")

            distance = f"{km:,} km".replace(",", ".")
            offer = money(asking, 1) if asking else "[isi harga penawaran]"
            draft = (f"Dijual {name.strip()} tahun {year}\n"
                     f"Jarak tempuh: {distance}\nKepemilikan: {owners[owner]}\n"
                     f"Jenis penjual: {seller_labels.get(seller, seller)}\nHarga penawaran: {offer}\n"
                     "Kondisi motor: [isi sesuai kondisi unit]\nLokasi: [isi lokasi]\nKontak: [isi kontak]")
            st.subheader("Draf iklan")
            st.text(draft)
            st.download_button("Unduh draf iklan (.txt)", draft, file_name="draf-iklan-motor.txt",
                               mime="text/plain; charset=utf-8", on_click="ignore")

st.markdown('<footer class="footer"><strong>Oto-Bike</strong><span>Temukan yang pas. Beli dengan lebih yakin.<br>Proyek Data Mining & SPK · Data historis, bukan penawaran pasar saat ini.</span></footer>', unsafe_allow_html=True)
