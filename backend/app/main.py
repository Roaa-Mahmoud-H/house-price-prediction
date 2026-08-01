"""
FastAPI entrypoint for the House Price Prediction backend.

Loads the trained scikit-learn Pipeline ONCE at startup (via lifespan),
exposes GET /health and POST /predict, and enables CORS for the frontend.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.services.inference import ModelService
from app.api.routes.prediction import router as prediction_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load the model and locations list once when the app starts."""
    settings = get_settings()
    app.state.model_service = ModelService(
        model_path=settings.model_path,
        locations_path=settings.locations_path,
    )
    yield
    # Nothing to clean up on shutdown for now.


app = FastAPI(
    title="House Price Prediction API",
    description="Serves a scikit-learn regression pipeline trained on the "
    "Kaggle 'House Price' dataset by Juhi Bhojani.",
    version="1.0.0",
    lifespan=lifespan,
)

settings = get_settings()

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(prediction_router)
