# ExoSense

ExoSense is a completed hackathon prototype for exploring stellar brightness
over time. The project is parked for local use. There are two ways to try it.

- **Browser demo** shows the interface with simulated results. It stays in the browser, even when you select your own file.
- **Python API** runs the saved random forest classifier on a CSV, calculates features and returns diagnostic plots. Treat the scores as experimental.

## Try the demo

With Node.js 22 and npm, run the following from the repository root.

```sh
cd frontend
npm ci
npm run dev
```

Open [127.0.0.1:3000](http://127.0.0.1:3000) and select **Use demo light curve**.
The [sample CSV](frontend/public/sample-data/synthetic_light_curve.csv) is synthetic.

## Run the classifier

From the repository root, create a Python 3.11 virtual environment and activate it.
On Windows use `py -3.11 -m venv .venv` and `.\.venv\Scripts\Activate.ps1`.
On macOS or Linux use `python3.11 -m venv .venv` and `source .venv/bin/activate`.

```sh
python -m pip install -e ./ml -r api/requirements.txt
cd api
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Open [the API docs](http://127.0.0.1:8000/docs) to try the endpoints.
In a second terminal at the repository root, submit the same sample to the model.

```sh
curl -F "file=@frontend/public/sample-data/synthetic_light_curve.csv" http://127.0.0.1:8000/analyze/
```

Use `curl.exe` in Windows PowerShell. The response includes the classification,
confidence, measured features and plots. No cloud account or API key is required.

## Project guide

- [Frontend](frontend/README.md) and [API](api/README.md), including Docker instructions
- [Model and data](ml/README.md) and [architecture](docs/architecture.md)
- [Local checks](scripts/README.md)

The repository has no automatic release workflow. The original hosting and credential
retirement are tracked separately in [issue #22](https://github.com/jorgebaptista/exo-sense/issues/22).
