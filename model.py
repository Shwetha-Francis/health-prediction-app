from pyexpat import features

import joblib
import numpy as np
from datetime import date

# LOAD THE TRAINED MODEL 
# We load the model once when this file is imported
# This avoids reloading it every time a prediction is made
try:
    model = joblib.load("model/health_model.pkl")
except FileNotFoundError:
    model = None


# HELPER: CONVERT NUMERIC VALUES TO CATEGORIES 
# The cardio dataset uses categorical codes for glucose and cholesterol:
# 1 = normal, 2 = above normal, 3 = well above normal
# Our app collects actual numeric values, so we convert them here
# using real medical thresholds

def categorize_glucose(glucose_mgdl):
    """
    Converts numeric glucose (mg/dL) to dataset category.
    Medical thresholds:
    - Normal fasting glucose  : below 100 mg/dL
    - Above normal (pre-diabetic): 100–125 mg/dL
    - Well above normal (diabetic): 126+ mg/dL
    """
    if glucose_mgdl < 100:
        return 1   # normal
    elif glucose_mgdl < 126:
        return 2   # above normal
    else:
        return 3   # well above normal


def categorize_cholesterol(cholesterol_mgdl):
    """
    Converts numeric cholesterol (mg/dL) to dataset category.
    Medical thresholds (American Heart Association):
    - Normal       : below 200 mg/dL
    - Above normal : 200–239 mg/dL
    - Well above   : 240+ mg/dL
    """
    if cholesterol_mgdl < 200:
        return 1   # normal
    elif cholesterol_mgdl < 240:
        return 2   # above normal
    else:
        return 3   # well above normal


def calculate_age(dob):
    """
    Calculates age in years from date of birth.
    dob is a Python date object (guaranteed by Streamlit date_input).
    """
    today = date.today()
    age = today.year - dob.year
    # Adjust if birthday hasn't occurred yet this year
    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1
    return age


# HAEMOGLOBIN RULE LAYER 
# Haemoglobin is not in the cardiovascular dataset
# So we apply established WHO medical thresholds directly
# This is medically accurate and fully defensible

def assess_haemoglobin(haemoglobin_gdl):
    """
    Assesses haemoglobin level using WHO thresholds (g/dL).

    WHO Normal ranges:
    - Adult men   : 13.5 – 17.5 g/dL
    - Adult women : 12.0 – 15.5 g/dL

    We use a general threshold of 12.0 as the lower bound
    and 17.5 as the upper bound for simplicity.
    """
    if haemoglobin_gdl < 8:
        return "severe_anaemia", " Severe Anaemia Risk"
    elif haemoglobin_gdl < 11:
        return "moderate_anaemia", " Moderate Anaemia Risk"
    elif haemoglobin_gdl < 12:
        return "mild_anaemia", " Mild Anaemia Risk"
    elif haemoglobin_gdl <= 17.5:
        return "normal", " Normal"
    else:
        return "high", " Abnormally High (Polycythaemia Risk)"


# MAIN PREDICTION FUNCTION 

def predict_health(glucose, haemoglobin, cholesterol, dob):
    """
    Main function called by the Streamlit app.

    Takes:
    - glucose      : numeric mg/dL  (e.g. 145)
    - haemoglobin  : numeric g/dL   (e.g. 13.5)
    - cholesterol  : numeric mg/dL  (e.g. 220)
    - dob          : Python date object (e.g. date(1990, 5, 15))

    Returns:
    - remarks (str): A full health summary string for the Remarks field
    """

    # Guard: if model failed to load, return a safe message
    if model is None:
        return " Prediction unavailable: model file not found. Please run train_model.py first."

    # Step 1 — Convert numeric inputs to categories the model understands
    gluc_cat  = categorize_glucose(glucose)
    chol_cat  = categorize_cholesterol(cholesterol)
    age       = calculate_age(dob)
    #Prepare model input and generate prediction
    features = np.array([[age, gluc_cat, chol_cat]])

    prediction = model.predict(features)[0]

    # Probability of cardiovascular disease
    cvd_prob = round(model.predict_proba(features)[0][1] * 100, 1)

    # Step 2 — CVD risk label based on model prediction
    # prediction: 0 = no risk, 1 = risk detected
    # cvd_prob: probability of CVD as a percentage
    if prediction == 1:
        cvd_risk = f"High Risk ({cvd_prob}% probability)"
    else:
        cvd_risk = f"Low Risk ({100 - cvd_prob}% probability of being healthy)"

    # Step 3 — Glucose status in plain text
    # Based on categorized value (1=normal, 2=above normal, 3=well above normal)
    if gluc_cat == 1:
        glucose_status = "Normal"
    elif gluc_cat == 2:
        glucose_status = "Above Normal - Pre-diabetic range"
    else:
        glucose_status = "Very High - Diabetic risk"

    # Step 4 — Cholesterol status in plain text
    # Based on American Heart Association thresholds
    if chol_cat == 1:
        cholesterol_status = "Normal"
    elif chol_cat == 2:
        cholesterol_status = "Borderline High"
    else:
        cholesterol_status = "Very High - High cardiovascular risk"

    # Step 5 — Haemoglobin status using WHO rule-based assessment
    # Haemoglobin is not in the CVD dataset so assessed separately
    # We strip emojis from the remark to keep output clean and professional
    _, haemoglobin_remark = assess_haemoglobin(haemoglobin)
    haemoglobin_status = haemoglobin_remark.replace("⚠️ ", "").replace("✅ ", "")

    # Step 6 — Combine all assessments into final Remarks string
    # Clean, professional format — no emojis, no labels like "ML Prediction:"
    # Each line covers one health indicator for easy reading
    remarks = (
    f"Cardiovascular Risk: {cvd_risk}\n"
    f"Glucose: {glucose_status} ({glucose} mg/dL)\n"
    f"Cholesterol: {cholesterol_status} ({cholesterol} mg/dL)\n"
    f"Haemoglobin: {haemoglobin_status} ({haemoglobin} g/dL)\n\n"
    f"Note: This is a screening tool and not a medical diagnosis."
)

    return remarks