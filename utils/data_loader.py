from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OWNER_LABELS = {"1st owner": "Pemilik pertama", "2nd owner": "Pemilik kedua", "3rd owner": "Pemilik ketiga", "4th owner": "Pemilik keempat", "4th owner & above": "Pemilik keempat atau lebih"}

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
    return data.reset_index(drop=True)

def money(value, rate=None):
    if pd.isna(value):
        return "Tidak tersedia"
    prefix = "Rp" if rate is not None else "INR "
    return prefix + f"{value * (rate if rate is not None else 1):,.0f}".replace(",", ".")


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

def filter_data(data, brand, budget, years, km, owner, query="", showroom=None):
    mask = (data.selling_price <= budget) & data.year.between(*years) & (data.km_driven <= km)
    if showroom is not None:
        mask &= data.ex_showroom_price.le(showroom)
    if brand != "Semua merek":
        mask &= data.brand.eq(brand)
    if owner != "Semua kepemilikan":
        mask &= data.owner_label.eq(owner)
    for word in query.strip().split():
        mask &= (data.name.str.contains(word, case=False, regex=False, na=False)
                 | data.brand.str.contains(word, case=False, regex=False, na=False))
    return data.loc[mask].copy()
