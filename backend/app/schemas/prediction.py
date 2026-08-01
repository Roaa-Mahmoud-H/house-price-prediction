"""Request/response schemas for the /predict endpoint.

IMPORTANT: these fields must exactly match the feature columns the model
pipeline was trained on in notebooks/house_price_model.ipynb
(numeric_features + categorical_features). If you change the notebook's
feature list, update this schema and services/preprocessing.py to match.
"""

from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    """One property listing to price."""

    location: str = Field(..., description="Location name, must exist in locations.json (unknown values map to 'other')")
    carpet_area_sqft: float = Field(..., gt=0, description="Carpet area in square feet")
    floor_num: int = Field(..., ge=0, description="Floor number (0 = ground)")
    bathroom: int = Field(..., ge=0)
    balcony: int = Field(..., ge=0)
    furnishing: str = Field(..., description='"Furnished" | "Semi-Furnished" | "Unfurnished"')
    transaction: str = Field(..., description='"New Property" | "Resale"')
    ownership: str
    facing: str

    model_config = {
        "json_schema_extra": {
            "example": {
                "location": "Whitefield",
                "carpet_area_sqft": 1200.0,
                "floor_num": 3,
                "bathroom": 2,
                "balcony": 1,
                "furnishing": "Semi-Furnished",
                "transaction": "Resale",
                "ownership": "Freehold",
                "facing": "East",
            }
        }
    }


class PredictionResponse(BaseModel):
    """Model output returned to the frontend."""

    predicted_price: float


class HealthResponse(BaseModel):
    status: str
