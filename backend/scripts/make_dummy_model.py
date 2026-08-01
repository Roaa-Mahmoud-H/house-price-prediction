"""Generate a throwaway model + locations.json so you can smoke-test the
backend (uvicorn, Swagger, pytest) BEFORE the real notebook training is
done. Delete backend/models/house_price.pkl afterwards and replace it with
the real one exported from notebooks/house_price_model.ipynb.

Run with:  python scripts/make_dummy_model.py
"""

import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUMERIC_FEATURES = ["carpet_area_sqft", "floor_num", "bathroom", "balcony"]
CATEGORICAL_FEATURES = ["location_grouped", "Furnishing", "Transaction", "Ownership", "facing"]

MODELS_DIR = Path(__file__).resolve().parent.parent / "models"
MODELS_DIR.mkdir(exist_ok=True)

rng = np.random.default_rng(42)
n = 200
df = pd.DataFrame({
    "carpet_area_sqft": rng.uniform(400, 3000, n),
    "floor_num": rng.integers(0, 20, n),
    "bathroom": rng.integers(1, 4, n),
    "balcony": rng.integers(0, 3, n),
    "location_grouped": rng.choice(["Whitefield", "Andheri", "other"], n),
    "Furnishing": rng.choice(["Furnished", "Semi-Furnished", "Unfurnished"], n),
    "Transaction": rng.choice(["New Property", "Resale"], n),
    "Ownership": rng.choice(["Freehold", "Leasehold"], n),
    "facing": rng.choice(["East", "West", "North", "South"], n),
})
y = df["carpet_area_sqft"] * 5000 + rng.normal(0, 100000, n)

preprocessor = ColumnTransformer([
    ("num", Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), NUMERIC_FEATURES),
    ("cat", Pipeline([("impute", SimpleImputer(strategy="most_frequent")), ("onehot", OneHotEncoder(handle_unknown="ignore"))]), CATEGORICAL_FEATURES),
])
model = Pipeline([("prep", preprocessor), ("reg", RandomForestRegressor(n_estimators=50, random_state=42))])
model.fit(df, y)

joblib.dump(model, MODELS_DIR / "house_price.pkl")
json.dump(sorted(df["location_grouped"].unique().tolist()), open(MODELS_DIR / "locations.json", "w"))

print(f"Dummy model + locations.json written to {MODELS_DIR}")
print("Remember to replace these with the real artifacts from the notebook.")
