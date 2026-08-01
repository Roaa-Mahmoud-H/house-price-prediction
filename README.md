# House Price Prediction — End-to-End ML Web App

An end-to-end machine learning product: a cleaned dataset and trained regression model,
a FastAPI backend serving predictions, and a React + TypeScript frontend where a user
enters property details and gets an estimated price.

## Overview

- **Dataset:** [House Price by Juhi Bhojani](https://www.kaggle.com/datasets/juhibhojani/house-price) (Kaggle, ~187,000 Indian property listings)
- **Notebook:** cleans the raw data, engineers features, trains and compares regression models, exports the winning model as a `scikit-learn` Pipeline.
- **Backend:** FastAPI service that loads the pipeline once at startup and serves `/predict`.
- **Frontend:** React + TypeScript + Vite single-page app with a validated form and result page.

## Architecture

```
Browser (React/Vite, :5173)
        │  POST /predict (JSON)
        ▼
FastAPI backend (:8000)
        │  model.predict(df)
        ▼
scikit-learn Pipeline (house_price.pkl)
  ColumnTransformer (impute + scale + one-hot)  →  Regressor
```

## Folder Structure

```
house-price-project/
├── notebooks/
│   ├── house_price_model.ipynb   # cleaning, EDA, training, evaluation, export
│   └── data/                     # put house_prices.csv here (not committed)
├── backend/
│   ├── app/
│   │   ├── main.py               # FastAPI app, CORS, lifespan model loading
│   │   ├── api/routes/prediction.py
│   │   ├── core/config.py
│   │   ├── schemas/prediction.py
│   │   └── services/
│   │       ├── preprocessing.py
│   │       └── inference.py
│   ├── models/                   # house_price.pkl + locations.json go here
│   ├── scripts/make_dummy_model.py  # optional: smoke-test the API before real training
│   ├── tests/test_prediction.py
│   ├── requirements.txt
│   ├── .env.example
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── api/predictionClient.ts
│   │   ├── components/PredictionForm.tsx
│   │   ├── pages/HomePage.tsx | ResultPage.tsx | NotFoundPage.tsx
│   │   ├── types/prediction.ts
│   │   └── App.tsx
│   ├── public/locations.json     # copy the real one from the notebook export
│   └── .env.example
├── .gitignore
└── README.md
```

## Tech Stack

| Layer | Tech |
|---|---|
| Modeling | Python, pandas, scikit-learn, joblib, matplotlib/seaborn |
| Backend | FastAPI, Pydantic v2, pydantic-settings, Uvicorn |
| Frontend | React, TypeScript, Vite, react-router-dom |
| Tooling | pytest, httpx (TestClient), Docker |

## Dataset

**House Price** by Juhi Bhojani — https://www.kaggle.com/datasets/juhibhojani/house-price

1. Download manually from the Kaggle page (or via CLI, see below) and unzip.
2. Place `house_prices.csv` in `notebooks/data/`.

```bash
pip install kaggle
# Get your API token: Kaggle → Settings → API → "Create New Token"
# Place kaggle.json in ~/.kaggle/ (macOS/Linux) or C:\Users\<you>\.kaggle\ (Windows)
kaggle datasets download -d juhibhojani/house-price -p notebooks/data --unzip
```

⚠️ Always verify the real columns after downloading with `df.columns` / `df.head()` —
never trust a description over the actual file.

## Installation

### 1. Notebook / model training

```bash
cd notebooks
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install jupyter pandas numpy scikit-learn matplotlib seaborn joblib
jupyter notebook house_price_model.ipynb
```

Run **Kernel → Restart & Run All**. This produces `house_price.pkl` and `locations.json`
inside `notebooks/`. Copy both into `backend/models/`, and copy `locations.json` into
`frontend/public/` too.

### 2. Backend Setup

```bash
cd backend
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env

# Optional smoke test before the real model exists:
python scripts/make_dummy_model.py

uvicorn app.main:app --reload
# Swagger UI: http://localhost:8000/docs
```

```bash
pytest    # runs backend/tests/test_prediction.py
```

### 3. Frontend Setup

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
# App: http://localhost:5173
```

### 4. Verify end-to-end

With the backend running on `:8000` and the frontend on `:5173`, open the app, fill in
the form, and submit — you should see a real predicted price on the result page (no
hardcoded values; every prediction goes through the API and the trained pipeline).

## Environment Variables

**backend/.env**

| Variable | Default | Description |
|---|---|---|
| `MODEL_PATH` | `models/house_price.pkl` | Path to the trained pipeline |
| `LOCATIONS_PATH` | `models/locations.json` | Path to the known-locations list |
| `CORS_ORIGINS` | `["http://localhost:5173"]` | Allowed frontend origins |

**frontend/.env**

| Variable | Default | Description |
|---|---|---|
| `VITE_API_BASE_URL` | `http://localhost:8000` | Backend base URL |

## API Documentation

### `GET /health`

```json
{ "status": "ok" }
```

### `POST /predict`

Request body:

```json
{
  "location": "Whitefield",
  "carpet_area_sqft": 1200,
  "floor_num": 3,
  "bathroom": 2,
  "balcony": 1,
  "furnishing": "Semi-Furnished",
  "transaction": "Resale",
  "ownership": "Freehold",
  "facing": "East"
}
```

### Example Request (curl)

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "location": "Whitefield",
    "carpet_area_sqft": 1200,
    "floor_num": 3,
    "bathroom": 2,
    "balcony": 1,
    "furnishing": "Semi-Furnished",
    "transaction": "Resale",
    "ownership": "Freehold",
    "facing": "East"
  }'
```

### Example Response

```json
{ "predicted_price": 8500000.0 }
```

## Model Metrics

> Fill in after running the notebook end-to-end on the real dataset:

| Model | MAE | RMSE | R² |
|---|---|---|---|
| Linear Regression | — | — | — |
| Random Forest | — | — | — |
| Gradient Boosting | — | — | — |

**Chosen model:** _(fill in, with a one-paragraph justification from Section 10/11 of the notebook)_

## Screenshots

_(placeholder — add screenshots of the running form and result page here)_

- `docs/screenshot-form.png`
- `docs/screenshot-result.png`

## GitHub Instructions

```bash
git init
git add .
git commit -m "House price prediction: notebook, FastAPI backend, React frontend"
git remote add origin https://github.com/<your-username>/house-price-app.git
git branch -M main
git push -u origin main
```

Make sure the repository is **public** and accessible before submitting, and that you
did **not** commit `.env`, `node_modules/`, `.venv/`, or the raw dataset CSV.
