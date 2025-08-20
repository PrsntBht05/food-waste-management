import pandas as pd

def to_int_safe(x, default=None):
    try:
        return int(x)
    except Exception:
        return default

def ensure_columns(df: pd.DataFrame, cols):
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return True
