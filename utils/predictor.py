from pathlib import Path
from functools import lru_cache
import joblib
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin


class PriceImputer(TransformerMixin, BaseEstimator):
    """Transform defined as __main__.PriceImputer in the training notebook."""
    def transform(self, X):
        result = X.copy()
        result["ex_showroom_price"] = (result["ex_showroom_price"]
            .fillna(result["name"].map(self.name_median_))
            .fillna(result["brand"].map(self.brand_median_))
            .fillna(self.global_median_))
        return result


def brand_for_model(name):
    text = name.lower().strip()
    for prefix, brand in (("royal enfield", "Royal Enfield"), ("hero honda", "Hero Honda"),
                          ("harley davidson", "Harley-Davidson"), ("activa", "Honda")):
        if text.startswith(prefix):
            return brand
    return text.split()[0].title()


@lru_cache(maxsize=1)
def load_model():
    return joblib.load(Path(__file__).resolve().parents[1] / "model_harga_motor.pkl")


def predict(name, year, seller, owner, km, showroom):
    inputs = pd.DataFrame([dict(name=name, year=year, seller_type=seller, owner=owner,
        km_driven=km, ex_showroom_price=showroom, brand=brand_for_model(name))])
    return float(load_model().predict(inputs)[0])
