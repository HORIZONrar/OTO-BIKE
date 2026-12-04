from pathlib import Path
import re
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OWNER_LABELS = {
    "1st owner": "Pemilik pertama",
    "2nd owner": "Pemilik kedua",
    "3rd owner": "Pemilik ketiga",
    "4th owner": "Pemilik keempat",
    "4th owner & above": "Pemilik keempat atau lebih",
}
SELLER_LABELS = {"Individual": "Perorangan", "Dealer": "Dealer"}
CATEGORY_ORDER = [
    "Semua kategori",
    "Skuter & Matic",
    "Sport & Naked",
    "Klasik & Cruiser",
    "Komuter Harian",
]

_SCOOTER_KEYS = (
    "activa", "aprilia", "aviator", "dio", "duet", "fascino", "flyte", "grazia",
    "gusto", "jupiter", "jupyter", "kristal", "let''s", "lets", "maestro",
    "navi", "pleasure", "ray", "rodeo", "scooty", "spectra", "streak", "bajaj super",
    "swish", "vespa", "wego", "yo style", "access", "alpha", "cygnus",
)
_CLASSIC_KEYS = (
    "royal enfield", "jawa", "harley", "avenger", "renegade", "intruder",
    "v12", "v15", "rx135", "rxg", "yamaha rx", "machismo", "bullet",
    "classic", "thunderbird", "thunder ", "electra",
)
_SPORT_KEYS = (
    "pulsar", "dominar", "apache", "cbr", "hornet", "x-blade", "trigger",
    "unicorn", "stunner", "karizma", "xtreme", "extreme", "hunk", "xpulse", "cbz",
    "ninja", "duke", "rc ", "rc200", "rc390", "hyosung", "benelli",
    "g310gs", "gixxer", "gsx", "mojo", "fazer", "fz", "r15", "r3",
    "himalayan", "continental gt", "interceptor",
)


def classify_category(name):
    """Kelompokkan model motor ke kategori utama berdasarkan nama unit."""
    text = " ".join(str(name).casefold().split())
    if any(k in text for k in _SCOOTER_KEYS):
        return "Skuter & Matic"
    if any(k in text for k in _SPORT_KEYS):
        return "Sport & Naked"
    if any(k in text for k in _CLASSIC_KEYS):
        return "Klasik & Cruiser"
    return "Komuter Harian"


def load_data(path=None):
    data = pd.read_csv(path or ROOT / "BIKE_DETAILS.csv")
    required = {"name", "selling_price", "year", "km_driven", "owner", "seller_type", "ex_showroom_price"}
    if not required.issubset(data.columns):
        raise ValueError("Kolom dataset tidak lengkap: " + ", ".join(sorted(required - set(data.columns))))
    data["id"] = data.index.astype(str)
    for col in ["selling_price", "year", "km_driven", "ex_showroom_price"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    data = data.dropna(subset=["name", "selling_price", "year", "km_driven"])
    data = data[(data.selling_price > 0) & (data.km_driven >= 0) & (data.year >= 1900) & (data.year % 1 == 0)].copy()
    data.loc[data.ex_showroom_price <= 0, "ex_showroom_price"] = float("nan")
    data["brand"] = data.name.str.split().str[0]
    data.loc[data.name.str.match(r"(?i)^activa\b", na=False), "brand"] = "Honda"
    data.loc[data.name.str.startswith("Royal Enfield", na=False), "brand"] = "Royal Enfield"
    data.loc[data.name.str.startswith("Hero Honda", na=False), "brand"] = "Hero Honda"
    data["owner_label"] = data.owner.map(OWNER_LABELS).fillna("Tidak tersedia")
    data["category"] = data.name.map(classify_category)
    return data.reset_index(drop=True)


def money(value, rate=None):
    if pd.isna(value):
        return "Tidak tersedia"
    prefix = "Rp" if rate is not None else "INR "
    return prefix + f"{value * (rate if rate is not None else 1):,.0f}".replace(",", ".")


def parse_number(text):
    raw = text.strip().lower()
    if not raw:
        return None
    short = re.fullmatch(r"([0-9]+(?:[.,][0-9]+)?)\s*(rb|ribu|jt|juta)", raw)
    if short:
        factor = 1_000 if short.group(2) in ("rb", "ribu") else 1_000_000
        return round(float(short.group(1).replace(",", ".")) * factor)
    if re.fullmatch(r"[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+", raw):
        return int(raw.replace(".", ""))
    return None


def parse_rupiah(text):
    cleaned = re.sub(r"^(?:rp\.?\s*)", "", text.strip(), flags=re.IGNORECASE)
    return parse_number(cleaned)


def comparable_bikes(data, name, year, km):
    def model_key(names):
        return (names.str.casefold().str.split().str.join(" ")
                .str.replace(r"^activa\b", "honda activa", regex=True))

    names = model_key(data["name"])
    target = model_key(pd.Series([name])).iat[0]
    matches = data.loc[names.eq(target)].drop_duplicates(
        ["year", "km_driven", "selling_price", "seller_type", "owner"]
    )
    return (matches.assign(year_gap=(matches.year - year).abs(), km_gap=(matches.km_driven - km).abs())
            .sort_values(["year_gap", "km_gap"], kind="stable").head(3))


def filter_data(
    data, brand, budget, years, km, owner, query="", showroom=None, seller="Semua penjual", category="Semua kategori"
):
    mask = data.year.between(*years)
    if budget is not None:
        mask &= data.selling_price <= budget
    if km is not None:
        mask &= data.km_driven <= km
    if showroom is not None:
        mask &= data.ex_showroom_price.le(showroom)
    if category and category != "Semua kategori" and "category" in data.columns:
        mask &= data.category.eq(category)
    if isinstance(brand, (list, tuple, set)):
        if brand and "Semua merek" not in brand:
            mask &= data.brand.isin(brand)
    elif brand != "Semua merek":
        mask &= data.brand.eq(brand)
    if owner != "Semua kepemilikan":
        mask &= data.owner_label.eq(owner)
    if seller == "Perorangan":
        mask &= data.seller_type.eq("Individual")
    elif seller == "Dealer":
        mask &= data.seller_type.eq("Dealer")
    cat_series = data["category"] if "category" in data.columns else pd.Series("", index=data.index)
    year_series = data["year"].astype("Int64").astype(str)
    for word in query.strip().split():
        mask &= (
            data.name.str.contains(word, case=False, regex=False, na=False)
            | data.brand.str.contains(word, case=False, regex=False, na=False)
            | cat_series.str.contains(word, case=False, regex=False, na=False)
            | year_series.str.contains(word, case=False, regex=False, na=False)
        )
    return data.loc[mask].copy()
