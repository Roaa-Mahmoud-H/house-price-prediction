import type { PredictionRequest, PredictionResponse } from "../types/prediction";

const BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

export class ApiRequestError extends Error {}

/** Calls POST /predict on the FastAPI backend. Throws ApiRequestError on failure. */
export async function predictPrice(payload: PredictionRequest): Promise<PredictionResponse> {
  let response: Response;
  try {
    response = await fetch(`${BASE_URL}/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
  } catch {
    throw new ApiRequestError("Could not reach the prediction API. Is the backend running?");
  }

  if (!response.ok) {
    let detail = "Prediction request failed.";
    try {
      const body = await response.json();
      detail = body.detail ?? detail;
    } catch {
      // ignore parse errors, use default message
    }
    throw new ApiRequestError(detail);
  }

  return response.json();
}

/** Fetches the list of known locations bundled in the frontend at build time. */
export async function fetchLocations(): Promise<string[]> {
  const response = await fetch("/locations.json");
  if (!response.ok) return [];
  return response.json();
}
