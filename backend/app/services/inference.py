"""Loads the trained model + locations list once, and runs inference."""

import json
import logging
from pathlib import Path
import numpy as np

import joblib

from app.services.preprocessing import request_to_dataframe

logger = logging.getLogger(__name__)


class ModelService:
    """Wraps the loaded sklearn Pipeline and the list of known locations."""

    def __init__(self, model_path: str, locations_path: str):
        self.model_path = Path(model_path)
        self.locations_path = Path(locations_path)
        self.model = self._load_model()
        self.known_locations = self._load_locations()

    def _load_model(self):
        if not self.model_path.exists():
            raise FileNotFoundError(
                f"Model file not found at {self.model_path}. "
                "Run the notebook (Phase 2) and copy house_price.pkl into backend/models/."
            )
        logger.info("Loading model from %s", self.model_path)
        return joblib.load(self.model_path)

    def _load_locations(self) -> set[str]:
        if not self.locations_path.exists():
            logger.warning(
                "locations.json not found at %s -- all locations will be treated as 'other'.",
                self.locations_path,
            )
            return set()
        with open(self.locations_path, "r", encoding="utf-8") as f:
            return set(json.load(f))

    def predict(self, payload: dict) -> float:
        """Run the pipeline on a single request payload and return a float price."""
        df = request_to_dataframe(payload, self.known_locations)
        prediction_log = self.model.predict(df)
        return float(np.expm1(prediction_log[0]))
