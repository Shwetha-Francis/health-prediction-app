# 🏥 MIRA — Medical Intelligence Robotic Automation

An AI-powered health prediction system built with Python and Streamlit.  
Predicts cardiovascular disease risk, diabetes risk, and anaemia risk  
from patient blood test results using a trained Machine Learning model.

---

## Features

- Full CRUD operations for patient records
- ML-powered health prediction (Random Forest Classifier)
- Cardiovascular disease risk assessment via trained model
- Haemoglobin anaemia risk assessment via WHO thresholds
- Input validation for all fields
- Persistent storage using SQLite
- Clean, intuitive Streamlit UI

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | Python |
| Database | SQLite |
| ML Model | Scikit-learn (Random Forest) |
| Dataset | Cardiovascular Disease Dataset (Kaggle, 70,000 records) |

---

## Project Structure
health-prediction-app/
├── app.py              # Main Streamlit application
├── database.py         # CRUD operations (SQLite)
├── model.py            # ML prediction + medical rule layer
├── train_model.py      # Model training script (run once)
├── validate.py         # Input validation functions
├── model/
│   └── health_model.pkl   # Trained ML model
├── data/
│   └── cardio_train.csv   # Training dataset
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation

---

## How to Run

**1. Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/health-prediction-app.git
cd health-prediction-app
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Train the model (run once)**
```bash
python train_model.py
```

**4. Launch the app**
```bash
streamlit run app.py
```

---

## ML Model Details

- **Algorithm:** Random Forest Classifier (100 estimators)
- **Dataset:** Cardiovascular Disease Dataset — 70,000 patient records
- **Features used:** Cholesterol, Glucose, Age, Systolic Blood Pressure
- **Accuracy:** 70.86% on test set
- **Prediction:** Cardiovascular disease risk (binary classification)

**Why 70.86% accuracy?**  
The model intentionally uses only 4 features that match our app's  
input fields. Using all 11 dataset features would yield ~80% but  
would require collecting data our app doesn't support.

---

## Health Assessment Logic

| Field | Method | Thresholds Used |
|---|---|---|
| Glucose | ML model input | AHA: <100 normal, 100–125 pre-diabetic, 126+ diabetic |
| Cholesterol | ML model input | AHA: <200 normal, 200–239 borderline, 240+ high |
| Haemoglobin | WHO rule layer | WHO: <12 anaemia risk, 12–17.5 normal, >17.5 high |

---

## Important Note

This application is a **screening tool only**.  
All predictions should be verified by a qualified medical professional.

---

## Author

**Shwetha Francis**  
B.Tech in AI & Data Science  
GitHub: [github.com/Shwetha-Francis](https://github.com/Shwetha-Francis)