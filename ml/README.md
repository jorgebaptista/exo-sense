# ExoSense ML Package

Machine learning utilities for detecting transiting exoplanets from stellar light curves. The package provides:

- Robust feature extraction for 1D photometric time series.
- A hybrid training pipeline that mixes curated Kepler light curves with synthetic augmentation to build a scikit-learn random forest classifier.
- A lightweight inference wrapper that can be embedded in the API.

## Development

```bash
# Create and activate virtual environment (recommended)
python3.11 -m venv .venv
source .venv/bin/activate

# Install runtime and development dependencies
python -m pip install -e . -r requirements.txt -r requirements-dev.txt

# Static analysis
mypy . --explicit-package-bases
ruff check .

# Run unit tests
pytest -v --cov=src
```

## Key modules

- `src/detection/types.py` — Typed helpers for representing and validating light curves.
- `src/detection/features.py` — Feature engineering and statistics used by the classifier.
- `src/detection/training.py` — Real/synthetic dataset builder and model training utility.
- `src/detection/model.py` — High-level wrapper for loading, persisting, and scoring the classifier.
- `src/detection/simulation.py` — Random light-curve simulator used for training and tests.
- `src/data/ingestion.py` — Catalog + light-curve ingestion utilities for building labeled datasets from NASA exports or local manifests.

### Ingestion pipeline

The repository includes metadata for six Kepler curves. To use real samples
for retraining, supply both of the following under `src/data/`.

- `kepler_curated_catalog.csv` with target IDs, dispositions and relative CSV filenames
- The corresponding light-curve CSVs in `light_curves/`

The helper functions in `src/data/ingestion.py` provide:

- `load_catalog(...)` to normalise disposition labels coming from TOI/KOI tables (comment-prefixed rows are handled automatically).
- `load_light_curve_csv(...)` to auto-detect common time/flux column names (e.g. `TIME`, `PDCSAP_FLUX`).
- `ingest_light_curves(...)` to combine catalogs with a directory of light-curve files, yielding labeled samples ready for feature extraction.

`train_default_model()` relies on `build_training_dataset()` to ingest this curated catalog and then augment it with simulator output for class balance. Remove or replace the files in `src/data/light_curves/` to point the pipeline at a different dataset; any missing files automatically trigger a synthetic-only fallback.

## Artifacts

See [model artifacts](artifacts/README.md) for how the saved classifier is loaded.
