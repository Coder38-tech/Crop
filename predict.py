
import os
import joblib
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "models")

# Load general model
general_model = joblib.load(
    os.path.join(MODEL_DIR, "rf_log_model.pkl")
)

general_preprocessor = joblib.load(
    os.path.join(MODEL_DIR, "preprocessor_no_area.pkl")
)

# Load all crop-specific models
crop_models = joblib.load(
    os.path.join(MODEL_DIR, "crop_models.pkl")
)


def predict_crop_yield(state, district, crop, season, year):

    input_data = pd.DataFrame([{
        "State_Name": state,
        "District_Name": district,
        "Crop_Year": int(year),
        "Season": season,
        "Crop": crop
    }])

    if crop in crop_models:

        model_info = crop_models[crop]

        crop_input = input_data[
            ["State_Name", "District_Name", "Crop_Year", "Season"]
        ]

        processed = model_info["preprocessor"].transform(crop_input)

        prediction_log = model_info["model"].predict(processed)[0]

        selected_model = "Crop-specific Random Forest"

    else:

        processed = general_preprocessor.transform(input_data)

        prediction_log = general_model.predict(processed)[0]

        selected_model = "General Random Forest"

    predicted_yield = max(0, np.expm1(prediction_log))

    return {
        "crop": crop,
        "state": state,
        "district": district,
        "season": season,
        "year": int(year),
        "predicted_yield": round(float(predicted_yield), 4),
        "model_used": selected_model
    }
