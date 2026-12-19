# ExoSense

**NASA Space Apps Challenge 2025** · [Jorge Baptista](https://github.com/jorgebaptista), [Diogo Porto](https://github.com/diogopipas) and [Pablo Del Rosario](https://github.com/pdelrc)

When a planet passes in front of its star, the star can appear a little dimmer.
Can a classifier pick out that pattern in a series of brightness measurements?
We built ExoSense to explore the question during a hackathon.

![Synthetic light curve showing one-percent dips at 0.3 and 1.3 days](docs/showcase/brightness.svg)

## What the classifier saw

We sent the [17 measurements above](frontend/public/sample-data/synthetic_light_curve.csv)
to the FastAPI endpoint. The saved random forest gave the `planet` class a
**94.19% score**. This example uses synthetic data. The score describes how the
model classified one curve and says nothing about its accuracy on real stars.

The two dips are **1 day apart**, but the model estimated **0.85 days**.
With just 17 samples spaced 0.1 days apart, the periodogram checks a coarse
set of frequencies. One cycle per day falls between the available bins.
That difference is a good reason to inspect the plots alongside the score.

[Prediction and features](docs/showcase/prediction.json) · [Light curve](docs/showcase/light_curve.png) · [Phase plot](docs/showcase/phase_folded.png) · [Diagnostics](docs/showcase/diagnostic.png)

## Browser walkthrough

The Next.js demo runs entirely in the browser. It simulates the result from
file size and random values, so the numbers change between runs. For a
reproducible prediction, [run the Python classifier](#run-the-classifier).

![The browser loads the bundled CSV and displays a simulated result](docs/showcase/demo.gif)

[View a still screenshot](docs/showcase/demo.png)

## How we built it

- **Jorge Baptista** worked on the API endpoints, PDF reports, Docker packaging and automated checks. The API processes uploads in memory and returns plots with the prediction.
- **Diogo Porto** built the Next.js interface for selecting a light curve and exploring simulated results.
- **Pablo Del Rosario** developed the machine learning pipeline, including feature extraction and model training. The random forest uses 15 features, including dip depth and signal strength.

The project is archived. Both parts run locally without cloud credentials.

## Try the browser demo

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
