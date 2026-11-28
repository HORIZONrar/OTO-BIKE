from html import escape
from pathlib import Path
from urllib.parse import urlencode
import pandas as pd
import streamlit as st

from utils.components import (
    BUYING_STEPS, INSPECTION_GROUPS, card_html, comparison_table_html, model_photo, photo_base64,
)
from utils.data_loader import (
    OWNER_LABELS, SELLER_LABELS, comparable_bikes, filter_data, load_data, money, parse_number, parse_rupiah,
)
from utils.predictor import PriceImputer, predict  # PriceImputer needed to unpickle model
from utils.saw import PROFILES, rank_bikes
from utils.styles import CSS

st.set_page_config(page_title="Oto-Bike | Temukan motor yang pas", page_icon="🏍️", layout="wide", initial_sidebar_state="collapsed")
st.markdown(CSS, unsafe_allow_html=True)

ROOT = Path(__file__).resolve().parent
RATE = 180
DEFAULT_BUDGET_RP = 25_000_000
BUDGET_PRESETS = [("≤ 5 jt", "Rp5.000.000"), ("≤ 10 jt", "Rp10.000.000"), ("≤ 15 jt", "Rp15.000.000"), ("Semua", "Semua")]
KM_PRESETS = [("≤ 15 rb", "15.000"), ("≤ 30 rb", "30.000"), ("≤ 50 rb", "50.000"), ("Semua", "Semua")]
OWNER_ORDER = ["1st owner", "2nd owner", "3rd owner", "4th owner", "4th owner & above"]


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

YEAR_BOUNDS = (int(df.year.min()), int(df.year.max()))
st.session_state.setdefault("view", "Cari motor")
st.session_state.setdefault("saved", [])
st.session_state.setdefault("page", 0)


def navigate(view):
    st.session_state.view = view


def toggle_save(bike_id):
    saved = st.session_state.saved
    if bike_id in saved:
        saved.remove(bike_id)
        st.toast("Motor dihapus dari Tersimpan.")
    else:
        saved.append(bike_id)
        st.toast("Motor ditambahkan ke Tersimpan.")


def reset_page():
    st.session_state.page = 0


def set_preset(state_key, value):
    st.session_state[state_key] = value
    st.session_state.page = 0


def reset_filters():
    st.session_state.query = ""
    st.session_state.brand_filter = []
    st.session_state.budget_text = money(DEFAULT_BUDGET_RP, 1)
    st.session_state.years_filter = YEAR_BOUNDS
    st.session_state.km_text = "Semua"
    st.session_state.owner_filter = "Semua kepemilikan"
    st.session_state.showroom_filter = None
    st.session_state.seller_filter = "Semua penjual"
    st.session_state.dedupe_catalog = False
    st.session_state.page = 0


def format_filter_text():
    raw_budget = st.session_state.get("budget_text", "").strip()
    if raw_budget.lower() in ("", "semua"):
        st.session_state.budget_text = "Semua"
    else:
        amount = parse_rupiah(raw_budget)
        if amount is not None and amount > 0:
            st.session_state.budget_text = money(amount, 1)

    raw_km = st.session_state.get("km_text", "").strip()
    if raw_km.lower() in ("", "semua"):
        st.session_state.km_text = "Semua"
    else:
        km = parse_number(raw_km)
        if km is not None and km >= 0:
            st.session_state.km_text = f"{km:,}".replace(",", ".")
    st.session_state.page = 0


def parse_optional_limit(text, parser, allow_zero=False):
    cleaned = text.strip().lower()
    if cleaned in ("", "semua"):
        return None, True
    val = parser(text)
    valid = val is not None and (val >= 0 if allow_zero else val > 0)
    return (val if valid else None), valid


def preset_buttons(caption, presets, active_val, valid, key_prefix, state_key, parser):
    st.caption(caption)
    for row in (presets[:2], presets[2:]):
        for col, (label, val) in zip(st.columns(2, gap="small"), row):
            target = None if val == "Semua" else parser(val)
            is_active = valid and active_val == target
            col.button(
                label, key=f"{key_prefix}_{label}", on_click=set_preset, args=(state_key, val),
                width="stretch", type="primary" if is_active else "secondary",
            )


def render_nav():
    saved_count = len(st.session_state.saved)
    with st.container(key="nav"):
        logo, n1, n2, n3, n4 = st.columns([3.4, 1.25, 1.25, 1.5, 1.45], vertical_alignment="center")
        logo.markdown(
            '<div class="brand"><div class="brand-name">Oto<span>-Bike</span></div>'
            '<div class="brand-sub">Katalog, SPK SAW & taksir harga motor bekas</div></div>',
            unsafe_allow_html=True,
        )
        nav_items = [
            (n1, "Cari motor", "Cari motor", ":material/directions_bike:"),
            (n2, "Jual motor", "Jual motor", ":material/sell:"),
            (n3, "Panduan membeli", "Panduan membeli", ":material/fact_check:"),
            (n4, f"Tersimpan ({saved_count})", "Tersimpan", ":material/bookmark:"),
        ]
        for col, label, target, icon in nav_items:
            col.button(
                label, icon=icon, on_click=navigate, args=(target,), width="stretch",
                type="primary" if st.session_state.view == target else "secondary",
            )


def render_cards(data, prefix, budget=None, show_saw=False, start_rank=1):
    for offset in range(0, len(data), 3):
        batch = data.iloc[offset : offset + 3]
        for col, (idx_pos, (_, row)) in zip(st.columns(3, gap="medium"), enumerate(batch.iterrows())):
            rank = start_rank + offset + idx_pos if show_saw else None
            saw_score = float(row["skor_saw"]) if show_saw and "skor_saw" in row else None
            with col, st.container(key=f"card_{prefix}_{row.id}"):
                st.markdown(card_html(row, RATE, budget, rank=rank, saw_score=saw_score), unsafe_allow_html=True)
                saved = row.id in st.session_state.saved
                st.button(
                    "Tersimpan (klik untuk hapus)" if saved else "Simpan ke perbandingan",
                    icon=":material/bookmark_added:" if saved else ":material/bookmark_add:",
                    key=f"save_{prefix}_{row.id}", on_click=toggle_save, args=(row.id,), width="stretch",
                )
                with st.expander("Detail catatan"):
                    avg_km = round(row.km_driven / max(1, 2026 - int(row.year)))
                    st.write(
                        f"**Penjual:** {SELLER_LABELS.get(row.seller_type, row.seller_type)} · "
                        f"**Rata-rata pakai:** {avg_km:,} km/tahun".replace(",", ".")
                    )
                    if pd.isna(row.ex_showroom_price):
                        st.caption("Harga baru (ex-showroom) tidak tercatat pada dataset untuk unit ini.")
                    else:
                        st.caption("Harga baru mengacu pada ex-showroom pada dataset asli.")
                    st.caption(f"Baris sumber CSV: {int(row.id) + 2}. Cocokkan odometer dengan kondisi fisik dan riwayat servis.")

                    photo, photo_label = model_photo(row["name"])
                    if photo:
                        st.caption(
                            f"Foto ({photo_label.lower()}): {photo['model']} — "
                            f"[{photo['author']}]({photo['source']}) · [{photo['license']}]({photo['license_url']})"
                        )
                    if photo_label != "Foto model":
                        if photo and photo.get("reference_url"):
                            st.caption(f"[Lihat {row['name'].strip()} di situs rujukan]({photo['reference_url']})")
                        else:
                            search = urlencode({"tbm": "isch", "q": f"{row['name'].strip()} {int(row.year)} India"})
                            st.caption(f"[Cari foto varian dan tahun ini](https://www.google.com/search?{search})")


def show_catalog():
    hero_photo, _ = model_photo("Royal Enfield Thunderbird 350")
    st.markdown(
        f"""
        <section class="intro">
          <div class="intro-copy">
            <h1>Ke kampus setiap hari.<br>Pilih motor yang pas.</h1>
            <p>Bandingkan motor bekas berdasarkan bujet, tahun, kilometer, atau peringkat SPK SAW sebelum survei langsung.</p>
            <div class="intro-stats">
              <span>{len(df):,} unit terdata</span>
              <span>{df.brand.nunique()} merek</span>
              <span>{money(df.selling_price.min(), RATE)} – {money(df.selling_price.max(), RATE)}</span>
            </div>
            <a class="budget-link" href="#temukan-motor-yang-pas">Jelajahi katalog ↓</a>
          </div>
          <figure>
            <img src="data:image/jpeg;base64,{photo_base64(hero_photo['asset'])}" alt="{escape(hero_photo['model'])}">
            <figcaption class="hero-credit">
              Foto <a href="{escape(hero_photo['source'])}" target="_blank" rel="noopener noreferrer">{escape(hero_photo['author'])}</a> ·
              <a href="{escape(hero_photo['license_url'])}" target="_blank" rel="noopener noreferrer">{escape(hero_photo['license'])}</a>
            </figcaption>
          </figure>
        </section>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("## Temukan motor yang pas")
    for key, val in (
        ("query", ""), ("brand_filter", []), ("budget_text", money(DEFAULT_BUDGET_RP, 1)),
        ("years_filter", YEAR_BOUNDS), ("km_text", "Semua"), ("owner_filter", "Semua kepemilikan"),
        ("showroom_filter", None), ("seller_filter", "Semua penjual"), ("dedupe_catalog", False), ("page_size", 9),
    ):
        st.session_state.setdefault(key, val)

    left, right = st.columns([1.05, 3.15], gap="medium")

    with left, st.container(key="filters_panel"):
        st.markdown("### Filter kriteria")
        selected_brands = st.multiselect("Merek", sorted(df.brand.unique()), key="brand_filter", placeholder="Semua merek", on_change=reset_page)

        cur_budget, budget_ok = parse_optional_limit(st.session_state.budget_text, parse_rupiah)
        preset_buttons("Bujet maksimum", BUDGET_PRESETS, cur_budget, budget_ok, "bp", "budget_text", parse_rupiah)
        budget_text = st.text_input("Bujet custom (mis. 12jt / Rp12.500.000 / Semua)", key="budget_text", max_chars=24, on_change=format_filter_text)
        budget_rp, budget_valid = parse_optional_limit(budget_text, parse_rupiah)
        if not budget_valid:
            st.error("Format bujet belum sesuai. Contoh: `15jt`, `Rp15.000.000`, atau `Semua`.")

        years = st.slider("Rentang tahun", *YEAR_BOUNDS, key="years_filter", on_change=reset_page) if YEAR_BOUNDS[0] < YEAR_BOUNDS[1] else YEAR_BOUNDS

        cur_km, km_ok = parse_optional_limit(st.session_state.km_text, parse_number, allow_zero=True)
        preset_buttons("Jarak tempuh maksimum", KM_PRESETS, cur_km, km_ok, "kp", "km_text", parse_number)
        km_text = st.text_input("Batas km custom (mis. 30rb / 30.000 / Semua)", key="km_text", max_chars=20, on_change=format_filter_text)
        km_limit, km_valid = parse_optional_limit(km_text, parse_number, allow_zero=True)
        if not km_valid:
            st.error("Format kilometer belum sesuai. Contoh: `30rb`, `30.000`, atau `Semua`.")

        present_owners = set(df.owner.unique())
        owners = ["Semua kepemilikan"] + [OWNER_LABELS[k] for k in OWNER_ORDER if k in present_owners]
        owner = st.selectbox("Kepemilikan", owners, key="owner_filter", on_change=reset_page)

        with st.expander("Filter lanjutan"):
            showroom_choices = [None] + [amount / RATE for amount in (5_000_000, 10_000_000, 15_000_000, 25_000_000, 50_000_000)]
            showroom = st.selectbox(
                "Harga baru (ex-showroom)", showroom_choices,
                format_func=lambda x: "Semua harga" if x is None else "Maks. " + money(x, RATE),
                key="showroom_filter", on_change=reset_page,
            )
            seller = st.selectbox("Jenis penjual", ["Semua penjual", "Perorangan", "Dealer"], key="seller_filter", on_change=reset_page)
            dedupe = st.checkbox(
                "Sembunyikan listing duplikat identik", key="dedupe_catalog", on_change=reset_page,
                help="Menyaring baris yang memiliki model, harga, tahun, km, dan kepemilikan sama persis.",
            )

        st.button("Atur ulang semua filter", on_click=reset_filters, width="stretch")

    with right:
        search_col, sort_col, size_col = st.columns([1.8, 1.25, 0.75], gap="small")
        query = search_col.text_input(
            "Cari model atau merek", key="query", placeholder="Misalnya Honda Dio, Classic 350, atau Yamaha",
            icon=":material/search:", on_change=reset_page,
        )
        order = sort_col.selectbox(
            "Urutkan hasil", ["Tahun terbaru", "Harga terendah", "Jarak terendah", "Sesuai prioritas saya"],
            key="order", on_change=reset_page,
        )
        page_size = size_col.selectbox("Per halaman", [6, 9, 12], key="page_size", on_change=reset_page)

        custom_weights = None
        profile = "Seimbang"
        if order == "Sesuai prioritas saya":
            prio_col, info_col = st.columns([1.2, 2], vertical_alignment="bottom")
            profile = prio_col.selectbox("Prioritas SAW", list(PROFILES) + ["Atur bobot sendiri"], key="priority", on_change=reset_page)
            if profile == "Atur bobot sendiri":
                with st.expander("Sesuaikan bobot kriteria SAW", expanded=True):
                    w1, w2, w3, w4 = st.columns(4)
                    wp = w1.slider("Harga", 0, 10, 4, key="w_price", on_change=reset_page)
                    wy = w2.slider("Tahun muda", 0, 10, 3, key="w_year", on_change=reset_page)
                    wk = w3.slider("KM rendah", 0, 10, 2, key="w_km", on_change=reset_page)
                    wo = w4.slider("Pemilik sedikit", 0, 10, 1, key="w_owner", on_change=reset_page)
                    custom_weights = (wp, wy, wk, wo)
                    total_w = sum(custom_weights)
                    if total_w > 0:
                        info_col.caption(
                            f"Bobot aktif: Harga {wp/total_w:.0%} · Usia {wy/total_w:.0%} · "
                            f"KM {wk/total_w:.0%} · Pemilik {wo/total_w:.0%}"
                        )
                    else:
                        info_col.caption("Semua bobot nol — memakai profil Seimbang.")
            else:
                wp, wy, wk, wo = PROFILES[profile]
                info_col.caption(f"Bobot SAW ({profile}): Harga {wp:.0%} · Usia {wy:.0%} · KM {wk:.0%} · Pemilik {wo:.0%}")

        budget_inr = budget_rp / RATE if budget_rp is not None else None
        filtered = filter_data(
            df, brand=selected_brands, budget=budget_inr, years=years,
            km=km_limit, owner=owner, query=query, showroom=showroom, seller=seller,
        )
        if dedupe and order != "Sesuai prioritas saya":
            filtered = filtered.drop_duplicates(["name", "selling_price", "year", "km_driven", "owner"])

        if order == "Sesuai prioritas saya":
            filtered = rank_bikes(filtered, "Seimbang" if profile == "Atur bobot sendiri" else profile, weights=custom_weights)
        else:
            col_name, asc = {"Tahun terbaru": ("year", False), "Harga terendah": ("selling_price", True), "Jarak terendah": ("km_driven", True)}[order]
            filtered = filtered.sort_values([col_name, "id"], ascending=[asc, True], kind="stable")

        chips = []
        if query.strip():
            chips.append(f"Cari: {query.strip()}")
        if selected_brands:
            chips.append("Merek: " + ", ".join(selected_brands))
        if budget_rp is not None:
            chips.append(f"Bujet ≤ {money(budget_rp, 1)}")
        if years != YEAR_BOUNDS:
            chips.append(f"Tahun {years[0]}–{years[1]}")
        if km_limit is not None:
            chips.append(f"KM ≤ {km_limit:,}".replace(",", "."))
        if owner != "Semua kepemilikan":
            chips.append(owner)
        if showroom is not None:
            chips.append("Harga baru ≤ " + money(showroom, RATE))
        if seller != "Semua penjual":
            chips.append(f"Penjual: {seller}")

        head_left, head_right = st.columns([2.2, 1], vertical_alignment="center")
        head_left.markdown(f"### {len(filtered):,} motor ditemukan".replace(",", "."))
        if not filtered.empty:
            head_left.caption(
                f"Rentang {money(filtered.selling_price.min(), RATE)} – {money(filtered.selling_price.max(), RATE)} · "
                f"Tahun {int(filtered.year.min())}–{int(filtered.year.max())} · Kurs simulasi Rp{RATE}/INR"
            )
        if chips:
            head_right.button("Bersihkan filter", on_click=reset_filters, width="stretch")
            st.markdown('<div class="filter-chips">' + "".join(f"<span>{escape(c)}</span>" for c in chips) + "</div>", unsafe_allow_html=True)

        if st.session_state.saved:
            s_count = len(st.session_state.saved)
            bar_l, bar_r = st.columns([2.5, 1.1], vertical_alignment="center")
            bar_l.markdown(
                f'<div class="save-bar"><strong>{s_count} motor tersimpan</strong>'
                f'<span>{"Siap dibandingkan berdampingan" if s_count >= 2 else "Simpan 1 motor lagi untuk membandingkan"}</span></div>',
                unsafe_allow_html=True,
            )
            bar_r.button(
                "Buka perbandingan →", on_click=navigate, args=("Tersimpan",),
                type="primary" if s_count >= 2 else "secondary", width="stretch",
            )

        if filtered.empty:
            st.info("Belum ada motor yang cocok dengan kombinasi filter saat ini. Coba longgarkan bujet, jarak tempuh, atau kata kunci.")
            st.button("Reset ke semua rekomendasi", on_click=reset_filters, type="primary")
        else:
            pages = (len(filtered) + page_size - 1) // page_size
            st.session_state.page = max(0, min(st.session_state.page, pages - 1))
            page = st.session_state.page
            start, end = page * page_size, min((page + 1) * page_size, len(filtered))
            st.caption(f"Menampilkan {start + 1}–{end} dari {len(filtered):,} motor".replace(",", "."))
            render_cards(filtered.iloc[start:end], "search", budget_inr, show_saw=(order == "Sesuai prioritas saya"), start_rank=start + 1)

            prev, info, nxt = st.columns([1, 2, 1], vertical_alignment="bottom")
            prev.button("← Sebelumnya", disabled=page == 0, on_click=lambda: st.session_state.update(page=st.session_state.page - 1), width="stretch")
            if pages == 1:
                info.markdown('<div class="page-single">Halaman 1 dari 1</div>', unsafe_allow_html=True)
            else:
                st.session_state.page_number = page + 1
                info.number_input(
                    f"Halaman (1–{pages})", min_value=1, max_value=pages, step=1,
                    key="page_number", on_change=lambda: st.session_state.update(page=st.session_state.page_number - 1),
                )
            nxt.button("Berikutnya →", disabled=page == pages - 1, on_click=lambda: st.session_state.update(page=st.session_state.page + 1), width="stretch")


def show_saved():
    st.title("Motor tersimpan & perbandingan")
    st.caption("Bandingkan hingga tiga motor secara berdampingan. Nilai terbaik pada tiap baris ditandai otomatis.")
    saved = df[df.id.isin(st.session_state.saved)]

    if saved.empty:
        st.info("Belum ada motor yang disimpan. Klik 'Simpan ke perbandingan' pada kartu di katalog.")
        st.button("Jelajahi katalog motor", on_click=navigate, args=("Cari motor",), type="primary")
        return

    top_l, top_r = st.columns([3, 1], vertical_alignment="bottom")
    labels = {row.id: f"{row['name']} · {int(row.year)} · {money(row.selling_price, RATE)}" for _, row in saved.iterrows()}
    selected = top_l.multiselect(
        "Pilih hingga 3 motor untuk dibandingkan", saved.id.tolist(),
        default=saved.id.tolist()[:3], format_func=lambda val: labels[val], max_selections=3,
    )
    if top_r.button("Kosongkan semua", width="stretch"):
        st.session_state.saved = []
        st.toast("Semua motor tersimpan dihapus.")
        st.rerun()

    if selected:
        comparison = saved.set_index("id").loc[selected].copy()
        comparison["id"] = comparison.index
        ranked = rank_bikes(comparison, "Seimbang")
        saw_scores = {row.id: float(row.skor_saw) for _, row in ranked.iterrows()}
        st.markdown(comparison_table_html(comparison, RATE, saw_scores=saw_scores), unsafe_allow_html=True)

        export_df = pd.DataFrame({
            "Model": comparison["name"],
            "Merek": comparison["brand"],
            "Tahun": comparison["year"].astype(int),
            "Harga jual (simulasi)": comparison["selling_price"].map(lambda x: money(x, RATE)),
            "Harga baru (ex-showroom)": comparison["ex_showroom_price"].map(lambda x: money(x, RATE)),
            "Jarak tempuh": comparison["km_driven"].map(lambda x: f"{int(x):,} km".replace(",", ".")),
            "Kepemilikan": comparison["owner_label"],
            "Penjual": comparison["seller_type"].replace(SELLER_LABELS),
            "Skor SAW (Seimbang)": comparison["id"].map(lambda i: round(saw_scores.get(i, 0), 3)),
        })
        act_l, act_r = st.columns([1.4, 2.6])
        act_l.download_button(
            "Unduh perbandingan (.csv)", export_df.to_csv(index=False).encode("utf-8-sig"),
            file_name="oto-bike-perbandingan.csv", mime="text/csv", on_click="ignore", width="stretch",
        )
        if len(selected) == 1:
            act_r.info("Simpan minimal 1 motor lagi untuk membandingkan spesifikasi secara berdampingan.")

    st.subheader(f"Semua unit tersimpan ({len(saved)})")
    render_cards(saved, "saved")


def show_guide():
    st.title("Panduan membeli dengan yakin")
    st.caption("Langkah praktis sebelum memakai tabunganmu — fokus pada dokumen, kondisi mesin, dan total biaya siap pakai.")

    for offset in range(0, len(BUYING_STEPS), 3):
        for col, (num, title, detail, tips) in zip(st.columns(3, gap="medium"), BUYING_STEPS[offset : offset + 3]):
            with col:
                st.markdown(
                    f'<div class="guide-card"><div class="guide-num">LANGKAH {num}</div>'
                    f"<h3>{escape(title)}</h3><p>{escape(detail)}</p></div>",
                    unsafe_allow_html=True,
                )
                with st.expander(f"Tips langkah {num}"):
                    for tip in tips:
                        st.markdown(f"• {tip}")

    st.markdown("---")
    calc_col, check_col = st.columns([1, 1.15], gap="large")

    with calc_col:
        st.subheader("Kalkulator biaya siap pakai")
        st.caption("Hitung anggaran bersih di luar harga unit agar tabunganmu tidak mepet.")
        saved_bikes = df[df.id.isin(st.session_state.saved)]
        default_unit = 8_500_000
        if not saved_bikes.empty:
            choices = ["Isi manual"] + saved_bikes.id.tolist()
            picked = st.selectbox(
                "Ambil patokan harga dari Tersimpan (opsional)", choices,
                format_func=lambda x: x if x == "Isi manual" else (
                    f"{saved_bikes.loc[saved_bikes.id == x, 'name'].iloc[0]} · "
                    f"{money(saved_bikes.loc[saved_bikes.id == x, 'selling_price'].iloc[0], RATE)}"
                ),
            )
            if picked != "Isi manual":
                default_unit = round(float(saved_bikes.loc[saved_bikes.id == picked, "selling_price"].iloc[0]) * RATE)

        with st.container(key="cost_calc"):
            unit_price = st.number_input("Harga beli motor (Rp)", min_value=0, value=default_unit, step=250_000)
            c1, c2 = st.columns(2)
            admin_cost = c1.number_input("Balik nama & pajak (Rp)", min_value=0, value=350_000, step=50_000)
            service_cost = c2.number_input("Servis awal & ganti oli (Rp)", min_value=0, value=300_000, step=50_000)
            gear_cost = st.number_input("Helm & perlengkapan (Rp)", min_value=0, value=250_000, step=50_000)
            extras = admin_cost + service_cost + gear_cost
            st.metric("Total anggaran disarankan", money(unit_price + extras, 1))
            if unit_price > 0:
                st.caption(f"Biaya tambahan di luar unit: {money(extras, 1)} (~{extras / unit_price:.1%} dari harga motor).")

    with check_col:
        st.subheader("Checklist survei unit")
        st.caption("Centang langsung saat memeriksa unit di lokasi, atau unduh untuk dibawa luring.")
        st.session_state.setdefault("inspection", {})
        all_items = [(group, item) for group, items in INSPECTION_GROUPS.items() for item in items]

        idx = 0
        for g_col, (group_name, items) in zip(st.columns(2, gap="medium"), INSPECTION_GROUPS.items()):
            g_col.markdown(f"**{group_name}**")
            for item in items:
                key = f"check_{idx}"
                st.session_state.setdefault(key, st.session_state.inspection.get(idx, False))
                st.session_state.inspection[idx] = g_col.checkbox(item, key=key)
                idx += 1

        total = len(all_items)
        done = sum(1 for i in range(total) if st.session_state.inspection.get(i))
        st.progress(done / total, text=f"{done} dari {total} pemeriksaan selesai ({round(done / total * 100)}%)")

        def clear_checks():
            for i in range(total):
                st.session_state.inspection[i] = False
                st.session_state[f"check_{i}"] = False

        b1, b2 = st.columns(2)
        b1.button("Reset centang", on_click=clear_checks, width="stretch")
        checklist_txt = "\n".join(f"[{'x' if st.session_state.inspection.get(i) else ' '}] ({grp}) {itm}" for i, (grp, itm) in enumerate(all_items))
        b2.download_button(
            "Unduh checklist (.txt)", checklist_txt, file_name="checklist-survei-motor.txt",
            mime="text/plain; charset=utf-8", on_click="ignore", width="stretch",
        )


def show_sell():
    st.title("Taksir harga jual motormu")
    from sklearn import __version__ as sklearn_version
    if sklearn_version != "1.6.1":
        st.error(f"Model memakai scikit-learn 1.6.1. Aplikasi ini sedang memakai {sklearn_version}.")
        st.info("Di Windows, jalankan Jalankan-OtoBike.cmd dari folder proyek untuk membuka aplikasi dengan lingkungan yang sesuai.")
        st.stop()

    st.caption("Estimasi memakai Linear Regression pada data historis India dengan kurs simulasi Rp180 per INR.")
    left, right = st.columns([1.05, 1.2], gap="large")
    present_owners = set(df.owner.unique())
    owners_ordered = {k: OWNER_LABELS[k] for k in OWNER_ORDER if k in present_owners}

    with left:
        model_name = st.selectbox("Model motor", sorted(df.name.unique()), key="sell_model")
        model_df = df[df.name == model_name]
        default_year = int(model_df.year.median()) if not model_df.empty else int(df.year.median())

        with st.form("prediction"):
            l, r = st.columns(2)
            year = l.number_input("Tahun produksi", min_value=YEAR_BOUNDS[0], max_value=YEAR_BOUNDS[1], value=default_year)
            km_input = r.text_input("Jarak tempuh (km)", value="30.000", max_chars=16, help="Bisa tulis 30.000 atau 30rb.")
            owner = l.selectbox("Kepemilikan", list(owners_ordered), format_func=owners_ordered.get)
            seller_types = sorted(df.seller_type.dropna().unique(), key=lambda s: (s != "Individual", s))
            seller = r.selectbox("Jenis penjual", seller_types, format_func=lambda x: SELLER_LABELS.get(x, x))
            new_price = st.text_input(
                "Harga baru ex-showroom (opsional)", placeholder="Mis. 15jt atau Rp15.000.000", max_chars=24,
                help="Jika kosong, model memakai median harga baru dari data latih.",
            )
            asking_price = st.text_input("Harga penawaran iklan (opsional)", placeholder="Kosongkan untuk memakai hasil estimasi", max_chars=24)
            run = st.form_submit_button("Hitung estimasi harga", type="primary", width="stretch")

        if run:
            km = parse_number(km_input)
            price = parse_rupiah(new_price) if new_price.strip() else None
            asking = parse_rupiah(asking_price) if asking_price.strip() else None
            if km is None or km < 0 or (new_price.strip() and (price is None or price <= 0)):
                st.error("Periksa jarak tempuh dan harga baru. Contoh valid: `30.000` / `30rb` dan `Rp15.000.000` / `15jt`.")
            elif asking_price.strip() and (asking is None or asking <= 0):
                st.error("Isi harga penawaran dengan rupiah lebih dari nol, misalnya `Rp8.500.000` atau `8.5jt`.")
            else:
                value = predict(model_name, year, seller, owner, km, price / RATE if price else float("nan"))
                st.session_state["last_prediction"] = dict(
                    name=model_name, year=int(year), km=int(km), owner=owner,
                    owner_label=owners_ordered[owner], seller=seller, value=value, asking=asking,
                )

    with right:
        preview_photo, _ = model_photo(model_name)
        thumb_html = f'<img src="data:image/jpeg;base64,{photo_base64(preview_photo["asset"])}" alt="{escape(preview_photo["model"])}">' if preview_photo else ""
        yr_min, yr_max = int(model_df.year.min()), int(model_df.year.max())
        yr_text = str(yr_min) if yr_min == yr_max else f"{yr_min}–{yr_max}"
        hist_summary = f"{len(model_df)} unit tercatat di dataset · Tahun {yr_text} · Median {money(model_df.selling_price.median(), RATE)}"
        st.markdown(f'<div class="model-preview">{thumb_html}<div><strong>{escape(model_name)}</strong><span>{escape(hist_summary)}</span></div></div>', unsafe_allow_html=True)

        last = st.session_state.get("last_prediction")
        if last and last["name"] == model_name:
            value = last["value"]
            if 0 < value < float("inf"):
                median_inr = model_df.selling_price.median()
                diff_pct = ((value - median_inr) / median_inr * 100) if median_inr > 0 else 0
                if abs(diff_pct) < 3:
                    ctx_note = "Selaras dengan median harga model ini di dataset"
                elif diff_pct > 0:
                    ctx_note = f"{diff_pct:.0f}% di atas median historis model ini"
                else:
                    ctx_note = f"{abs(diff_pct):.0f}% di bawah median historis model ini"
                km_fmt = f"{last['km']:,}".replace(",", ".")
                st.markdown(
                    f"""
                    <div class="est-card">
                      <small>Estimasi harga jual · {escape(last['name'])} ({last['year']} · {km_fmt} km)</small>
                      <div class="est-price">{money(value, RATE)}</div>
                      <div class="est-sub">Kisaran negosiasi wajar (±10%): {money(value * 0.9, RATE)} – {money(value * 1.1, RATE)}</div>
                      <div class="est-note">{escape(ctx_note)}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.warning("Model menghasilkan nilai di luar rentang harga yang masuk akal. Periksa kembali data unit.")

            st.subheader("Motor pembanding di dataset")
            similar = comparable_bikes(df, last["name"], last["year"], last["km"])
            comparison = pd.DataFrame({
                "Model": similar.name,
                "Tahun": similar.year.astype(int).astype(str),
                "Jarak tempuh": similar.km_driven.map(lambda x: f"{x:,.0f} km".replace(",", ".")),
                "Kepemilikan": similar.owner_label,
                "Penjual": similar.seller_type.replace(SELLER_LABELS),
                "Harga tercatat": similar.selling_price.map(lambda x: money(x, RATE)),
            })
            st.dataframe(comparison, hide_index=True, width="stretch")

            distance = f"{last['km']:,} km".replace(",", ".")
            if last["asking"]:
                offer = money(last["asking"], 1)
            elif 0 < value < float("inf"):
                offer = money(round(value * RATE / 100_000) * 100_000, 1)
            else:
                offer = "[isi harga penawaran]"

            draft = (
                f"Dijual {last['name'].strip()} tahun {last['year']}\n"
                f"Jarak tempuh: {distance}\nKepemilikan: {last['owner_label']}\n"
                f"Jenis penjual: {SELLER_LABELS.get(last['seller'], last['seller'])}\n"
                f"Harga penawaran: {offer} (nego wajar)\n"
                "Kondisi motor: [isi kondisi mesin, ban, pajak STNK/BPKB]\n"
                "Lokasi: [isi kecamatan/kota]\nKontak: [isi nomor WhatsApp]"
            )
            st.subheader("Draf iklan siap salin")
            st.code(draft, language=None)
            st.download_button("Unduh draf iklan (.txt)", draft, file_name="draf-iklan-motor.txt", mime="text/plain; charset=utf-8", on_click="ignore")
        else:
            st.info("Lengkapi tahun, kilometer, dan kepemilikan di sebelah kiri lalu klik **Hitung estimasi harga**.")


render_nav()
{"Cari motor": show_catalog, "Tersimpan": show_saved, "Panduan membeli": show_guide, "Jual motor": show_sell}[st.session_state.view]()

st.markdown(
    '<footer class="footer"><strong>Oto-Bike</strong>'
    '<span>Temukan yang pas. Beli dengan lebih yakin.<br>'
    "Proyek Data Mining & SPK · Data historis, bukan penawaran pasar saat ini.</span></footer>",
    unsafe_allow_html=True,
)
