# AAVAIL Revenue Prediction API (AI Workflow Capstone)

This repository contains the final Capstone Project for the IBM AI Enterprise Workflow course. It implements an automated machine learning pipeline to forecast revenue across different countries for the AAVAIL business.

## Project Structure

- `app.py`: Flask application exposing `/predict` and `/train` REST endpoints.
- `model.py`: Core machine learning scripts (training and prediction) using a Random Forest model.
- `cslib.py`: Data ingestion, cleaning, and feature engineering pipeline.
- `logger.py`: Logging utility to track model performance (RMSE, latency, inputs) in `logs/`.
- `unittests/`: Contains comprehensive unit tests for the API, Model, and Logging.
- `run-model-test.py`: Single script to execute all test suites.
- `Dockerfile`: Specification to containerize the API.
- `EDA.ipynb` & `Modeling.ipynb`: Jupyter notebooks documenting data visualization, multiple models comparison, and baseline evaluations.

## Setup and Installation

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Unit Tests:**
   ```bash
   python run-model-test.py
   ```
   All tests run in an isolated environment (`test=True`), meaning they write to test-specific models and log files rather than overwriting production data.

3. **Start the API:**
   ```bash
   python app.py
   ```
   The Flask server will start on `http://0.0.0.0:8080`.

## Docker

To build and run the Docker container:

```bash
docker build -t aavail-ml-api .
docker run -p 8080:8080 aavail-ml-api
```

## API Usage

**1. Train the model**
```bash
curl -X POST http://127.0.0.1:8080/train \
     -H "Content-Type: application/json" \
     -d '{"test": false}'
```

**2. Request a prediction**
You can specify a country (e.g., `united_kingdom`, `eire`) or use `all` for combined predictions.
```bash
curl -X POST http://127.0.0.1:8080/predict \
     -H "Content-Type: application/json" \
     -d '{"country": "all", "year": 2023, "month": 12, "test": false}'
```
