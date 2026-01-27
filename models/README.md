# Models Directory

This directory stores trained machine learning models from notebook 03.

## Expected Files

After running [03-surrogate.ipynb](../notebooks/03-surrogate.ipynb):

- `rf_laptime_predictor.pkl` - Trained Random Forest model
- `feature_names.json` - List of input feature names
- `model_metrics.json` - Performance metrics ($R^2$, MAE, RMSE, etc.)

## Usage

Load a trained model:

```python
import joblib

model = joblib.load('models/rf_laptime_predictor.pkl')
predictions = model.predict(X_new)
```

## Note

Model files are excluded from git (see .gitignore) due to size.
Regenerate by running notebook 03.

