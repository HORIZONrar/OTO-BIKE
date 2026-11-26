PROFILES = {
    "Seimbang": (0.40, 0.25, 0.25, 0.10),
    "Harga rendah": (0.55, 0.20, 0.15, 0.10),
    "Tahun muda": (0.20, 0.50, 0.20, 0.10),
    "Kilometer rendah": (0.20, 0.20, 0.50, 0.10),
}
OWNERS = {"1st owner": 1, "2nd owner": 2, "3rd owner": 3, "4th owner": 4}


def rank_bikes(data, profile):
    ranked = data.drop_duplicates(["name", "selling_price", "year", "km_driven", "owner"]).copy()
    owner = ranked.owner.map(OWNERS)
    costs = [ranked.selling_price, 2026 - ranked.year + 1, ranked.km_driven, owner]
    score = 0
    for values, weight in zip(costs, PROFILES[profile]):
        # Shift the kilometer scale only when zero would make min/value undefined.
        if values.min() == 0:
            values = values + 1
        score += weight * values.min() / values
    ranked["skor_saw"] = score
    return ranked.sort_values(["skor_saw", "selling_price", "km_driven"], ascending=[False, True, True], kind="stable")
