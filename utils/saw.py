import pandas as pd
import numpy as np


def hitung_saw(df, w_harga=4, w_tahun=3, w_km=2, w_pemilik=1, top_n=9):
    data = df.copy()

    # konversi owner ke angka
    peta_owner = {"1st owner": 1, "2nd owner": 2, "3rd owner": 3, "4th owner & above": 4}
    data["owner_num"] = data["owner"].map(peta_owner).fillna(3)

    total_bobot = w_harga + w_tahun + w_km + w_pemilik
    if total_bobot == 0:
        total_bobot = 1

    kriteria = {
        "harga_jual_idr": {"w": w_harga / total_bobot, "tipe": "cost"},
        "year":           {"w": w_tahun  / total_bobot, "tipe": "benefit"},
        "km_driven":      {"w": w_km     / total_bobot, "tipe": "cost"},
        "owner_num":      {"w": w_pemilik/ total_bobot, "tipe": "cost"},
    }

    skor = pd.Series(0.0, index=data.index)

    for kolom, meta in kriteria.items():
        vals = data[kolom].astype(float)

        if meta["tipe"] == "benefit":
            maks = vals.max()
            norm = vals / maks if maks != 0 else vals * 0
        else:
            mins = vals.min()
            norm = mins / vals.where(vals != 0, np.nan)
            norm = norm.fillna(0)

        skor += norm * meta["w"]

    data["skor_saw"] = skor
    return data.sort_values("skor_saw", ascending=False).head(top_n).reset_index(drop=True)
