"""Turn a validated PredictionRequest into the one-row DataFrame the
exported sklearn Pipeline expects.

Because the notebook exports a full Pipeline (ColumnTransformer + model),
no manual scaling/encoding happens here -- we only need to (1) build a
DataFrame with the exact column names used at training time, and
(2) map unknown/unseen locations to "other".
"""

import pandas as pd

NUMERIC_FEATURES = ["carpet_area_sqft", "floor_num", "bathroom", "balcony"]
CATEGORICAL_FEATURES = ["location_grouped", "Furnishing", "Transaction", "Ownership", "facing"]


def request_to_dataframe(payload: dict, known_locations: set[str]) -> pd.DataFrame:
    """Build a single-row DataFrame ready to feed into the trained pipeline.

    Args:
        payload: dict from PredictionRequest.model_dump().
        known_locations: set of locations seen during training (from locations.json).

    Returns:
        A 1-row pandas DataFrame with columns matching the training features.
    """
    location = payload["location"]
    location_grouped = location if location in known_locations else "other"

    row = {
        "carpet_area_sqft": payload["carpet_area_sqft"],
        "floor_num": payload["floor_num"],
        "bathroom": payload["bathroom"],
        "balcony": payload["balcony"],
        "location_grouped": location_grouped,
        "Furnishing": payload["furnishing"],
        "Transaction": payload["transaction"],
        "Ownership": payload["ownership"],
        "facing": payload["facing"],
    }

    return pd.DataFrame([row], columns=NUMERIC_FEATURES + CATEGORICAL_FEATURES)
