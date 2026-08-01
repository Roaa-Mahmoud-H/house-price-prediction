"""Routes: GET /health and POST /predict."""

from fastapi import APIRouter, HTTPException, Request

from app.schemas.prediction import HealthResponse, PredictionRequest, PredictionResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["meta"])
def health() -> HealthResponse:
    """Simple liveness check."""
    return HealthResponse(status="ok")


@router.post("/predict", response_model=PredictionResponse, tags=["prediction"])
def predict(payload: PredictionRequest, request: Request) -> PredictionResponse:
    """Predict a house price from listing details using the loaded pipeline."""
    model_service = request.app.state.model_service
    try:
        price = model_service.predict(payload.model_dump())
    except Exception as exc:  # pragma: no cover - defensive guard
        raise HTTPException(status_code=500, detail=f"Prediction failed: {exc}") from exc
    return PredictionResponse(predicted_price=price)
