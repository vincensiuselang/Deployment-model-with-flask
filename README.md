# Wine Classifier – Flask Deployment

A simple Flask web app to serve a scikit-learn model (`wine_model.pkl`) for classifying wine cultivars. The UI is rendered from `templates/index.html` and predictions are made from form inputs on the root route (`/`).

## Project Structure

- `app.py`: Flask application entrypoint (loads model and handles form submit on `/`).
- `templates/index.html`: HTML form for entering feature values and displaying prediction.
- `wine_model.pkl`: Trained scikit-learn model (loaded with `joblib`).
- `knn_classification.ipynb`: Notebook used to train/export the model (optional/reference).

## Requirements

- Python 3.8+
- Packages:
  - Flask
  - numpy
  - joblib
  - scikit-learn (required to load some models/pipelines saved with joblib)

You can create a `requirements.txt` like below if you don’t already have one:

```
Flask>=2.2
numpy>=1.22
joblib>=1.2
scikit-learn>=1.1
```

## Setup

1. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   If you don’t have `requirements.txt`, install directly:
   ```bash
   pip install Flask numpy joblib scikit-learn
   ```

## Run Locally

Ensure `wine_model.pkl` is present in the project root, then run:
```bash
python app.py
```
The app runs at:
```
http://127.0.0.1:5000/
```

## Usage

The app exposes a single page at `/` that accepts a POST with the following fields (all required and parsed as floats):

- `alcohol`
- `malic_acid`
- `ash`
- `alcalinity_of_ash`
- `magnesium`
- `total_phenols`
- `flavanoids`
- `nonflavanoid_phenols`
- `proanthocyanins`
- `color_intensity`
- `hue`
- `od280/od315_of_diluted_wines`
- `proline`

The model returns a class index mapped to these names:
- `Cultivar 1`
- `Cultivar 2`
- `Cultivar 3`

### Example cURL (form-encoded)
```bash
curl -X POST http://127.0.0.1:5000/ \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  --data 'alcohol=13.2' \
  --data 'malic_acid=1.7' \
  --data 'ash=2.4' \
  --data 'alcalinity_of_ash=16.8' \
  --data 'magnesium=100' \
  --data 'total_phenols=2.4' \
  --data 'flavanoids=2.0' \
  --data 'nonflavanoid_phenols=0.3' \
  --data 'proanthocyanins=1.9' \
  --data 'color_intensity=5.5' \
  --data 'hue=1.0' \
  --data 'od280/od315_of_diluted_wines=3.0' \
  --data 'proline=1000'
```

## Notes on the Model File

- `app.py` loads the model via:
  ```python
  model = joblib.load('wine_model.pkl')
  ```
- Keep `wine_model.pkl` in the same directory as `app.py` when running.
- If your saved model is a scikit-learn Pipeline, ensure `scikit-learn` is installed in the runtime.

## Retraining / Updating the Model

- Use `knn_classification.ipynb` to retrain or tweak the model.
- Export the trained model with joblib:
  ```python
  import joblib
  joblib.dump(model, 'wine_model.pkl')
  ```
- Replace the existing `wine_model.pkl` in the project root and restart the app.

## Production Deployment

For a simple production setup (Linux), run with Gunicorn:
```bash
pip install gunicorn
gunicorn -w 2 -b 0.0.0.0:8000 app:app
```

Optional files for PaaS (e.g., Render/Heroku/Railway):
- `Procfile` example:
  ```
  web: gunicorn app:app --workers 2 --preload --timeout 120 --bind 0.0.0.0:${PORT}
  ```
- Ensure `requirements.txt` is committed and `wine_model.pkl` is included in the deployment.

## Troubleshooting

- If you see `Error: ...` on the page, one of the inputs may be missing or non-numeric.
- If model loading fails, verify that `wine_model.pkl` exists and was saved with a compatible scikit-learn/joblib version.
- When running behind a proxy or container, check that the bound host/port are exposed correctly.

## 📲 Connect with Me

Stay in touch & let's collab! 👇  
- 🐦 [Twitter](https://X.com/swagtutupkup)  
- 💻 [GitHub](https://github.com/vincensiuselang)  
- 📸 [Instagram](https://www.instagram.com/vincenelang)  
- 🎵 [Tiktok](https://www.tiktok.com/@vintec69.pkl)

---

> _Made with coffee ☕, curiosity 🧠, and some real late nights 🌙 by Vincen_