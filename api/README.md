# ExoSense API

FastAPI backend for exoplanet detection and analysis.

## Overview

The `/analyze/` endpoint processes an uploaded CSV in memory using the shared `ml` package.

1. Light curves are parsed and validated.
2. The trained `ExoplanetModel` generates a probability-based classification and feature vector.
3. Diagnostic plots and metadata are returned to the client.

The first call to the model will lazily train a scikit-learn classifier (or load an existing artifact from `ml/artifacts/exoplanet_classifier.joblib`).

## Development

From `api/` in an activated Python 3.11 virtual environment, install the model
in editable mode so it can locate the bundled classifier.

```bash
python -m pip install -e ../ml -r requirements.txt -r requirements-dev.txt
uvicorn main:app --reload --port 8000
```

## Local Docker run

Build from the repository root so Docker can include both the API and ML package.

```bash
docker build -f api/Dockerfile -t exosense-api .
docker run --rm -p 127.0.0.1:8080:8080 exosense-api
```

Check [the health endpoint](http://127.0.0.1:8080/healthz) for `{"status":"ok"}`.
The image includes the repository's trained classifier. The Dockerfile's
[build context rules](Dockerfile.dockerignore) exclude local uploads and datasets.

## API Endpoints

- `GET /healthz` - Health check
- `POST /analyze/` - Submit a CSV with numeric `time` and `flux` columns in the `file` form field.
- `POST /analyze/batch` - Submit up to ten CSV files.
- `POST /report/generate` - Send a complete analysis response to create a PDF in `storage/reports/`.

See the [local API docs](http://127.0.0.1:8000/docs) for request schemas and
the [architecture notes](../docs/architecture.md) for prototype limits.
