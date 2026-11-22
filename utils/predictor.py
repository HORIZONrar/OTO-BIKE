from pathlib import Path
from functools import lru_cache

@lru_cache(maxsize=1)
def load_model():
    """Load the supplied artifact only; no training or guessed feature encodings."""
    import joblib
    return joblib.load(Path(__file__).resolve().parents[1] / "model_harga_motor.pkl")
