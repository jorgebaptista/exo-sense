# ExoSense architecture

## Browser demo

The [Next.js page](../frontend/app/exo-sense.tsx) takes a file or loads the
bundled example and simulates a classification in the browser. The page uses
file size and random values. It does not call the [API client](../frontend/lib/api.ts).

## API and model

1. [FastAPI](../api/main.py) accepts a multipart CSV at `POST /analyze/`. The [analysis router](../api/routers/analyze.py) reads the time and flux columns in memory.
2. The [model service](../api/services/model_service.py) sorts the samples, removes non-finite pairs and loads a single classifier per process.
3. The [ML package](../ml/src/detection/) extracts features and scores the curve. The API returns the prediction, metrics and plots as data URLs.
4. `POST /report/generate` accepts a complete analysis response and saves a PDF under `storage/reports/` in the API working directory. Only the report is persisted.

The prototype has no database. Separate requests cannot recover an analysis from
its ID. TIC lookup and report download are unfinished routes that return HTTP 501.
