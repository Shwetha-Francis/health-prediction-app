import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

# 1. LOAD DATASET 
print("Loading dataset...")
df = pd.read_csv("data/cardio_train.csv", sep=";")
# Note: this dataset uses semicolon (;) as separator, not comma
# so we pass sep=";" to read it correctly

print(f"Dataset shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print(f"\nFirst 5 rows:\n{df.head()}")


# 2. UNDERSTAND THE COLUMNS WE USE
# gluc        → glucose level       (1=normal, 2=above normal, 3=well above normal)
# cholesterol → cholesterol level   (1=normal, 2=above normal, 3=well above normal)
# age         → converted to years  (original dataset stores age in days)
# cardio      → target label        (0=no cardiovascular disease, 1=has CVD)
#
# Our app field   →   Dataset feature
# Glucose         →   gluc          (direct match, categorical)
# Cholesterol     →   cholesterol   (direct match, categorical)
# Age from DOB    →   age           (calculated from DOB in the app)
# Haemoglobin     →   NOT in dataset (assessed separately using WHO rules in predictor.py)


# 3. CLEAN & PREPARE DATA
print("\nCleaning data...")

# Convert age from days to years (more meaningful and readable)
df["age"] = (df["age"] / 365).round(1)

print(f"Shape after cleaning: {df.shape}")


#  4. SELECT FEATURES 
# We use exactly 3 features — matching what our app collects from the user
# No blood pressure collected → not included as a feature
features = ["cholesterol", "gluc", "age"]
target   = "cardio"

X = df[features]
y = df[target]

print(f"\nFeatures used: {features}")
print(f"Target distribution:\n{y.value_counts()}")


# 5. SPLIT DATA 
# test_size=0.2  → 80% training, 20% testing
# stratify=y     → ensures equal class distribution in both splits
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print(f"\nTraining samples : {X_train.shape[0]}")
print(f"Testing  samples : {X_test.shape[0]}")


# 6. BUILD PIPELINE 
# Pipeline chains StandardScaler + RandomForest together
# This ensures scaling is applied consistently during both training and prediction
pipeline = Pipeline([
    ("scaler", StandardScaler()),        # normalizes feature values
    ("model",  RandomForestClassifier(
        n_estimators=200,                # 200 decision trees
        max_depth=10,            # prevent overfitting
        min_samples_split=5,
        random_state=42,                 # for reproducibility
        class_weight="balanced"          # handles class imbalance automatically
    ))
])


# 7. TRAIN 
print("\nTraining model...")
pipeline.fit(X_train, y_train)
print("Training complete!")


# 8. EVALUATE 
print("\nEvaluating...")
y_pred = pipeline.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2%}")

print("\nClassification Report:")
print(classification_report(
    y_test, y_pred,
    target_names=["No CVD Risk", "CVD Risk"]
))


# 9. SAVE MODEL 
# Save the entire pipeline (scaler + model together)
# This ensures prediction input is scaled the same way as training data
os.makedirs("model", exist_ok=True)
model_path = "model/health_model.pkl"
joblib.dump(pipeline, model_path)
print(f"\nModel saved to: {model_path}")
print("Done! You can now run app.py")