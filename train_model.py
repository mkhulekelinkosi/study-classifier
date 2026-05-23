"""
Train a Random Forest classifier to predict the best study method for a student.

Outputs:
  - models/study_method_model.pkl
  - models/label_encoders.pkl
  - models/feature_names.pkl
"""

import pandas as pd
import numpy as np
import pickle
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report

# ── Load data ──────────────────────────────────────────────────────────────────
print("Loading data...")
df = pd.read_csv("data/students.csv")
print(f"Loaded {len(df)} rows.")

LABEL_MAP = {0: "Active Recall", 1: "Summarization", 2: "Mind Mapping"}

CATEGORICAL_COLS = [
    "learning_style",
    "preferred_session_length",
    "subject_type",
    "note_taking_habit",
    "test_performance",
    "study_goal",
]
NUMERIC_COLS = [
    "attention_span_minutes",
    "self_discipline_score",
    "creativity_score",
    "memory_retention_score",
]

# ── Encode categorical features ────────────────────────────────────────────────
print("Encoding features...")
label_encoders = {}
df_enc = df.copy()

for col in CATEGORICAL_COLS:
    le = LabelEncoder()
    df_enc[col] = le.fit_transform(df_enc[col])
    label_encoders[col] = le

FEATURE_COLS = CATEGORICAL_COLS + NUMERIC_COLS
X = df_enc[FEATURE_COLS]
y = df_enc["study_method"]

# ── Train / test split ─────────────────────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# ── Train model ────────────────────────────────────────────────────────────────
print("Training Random Forest...")
clf = RandomForestClassifier(
    n_estimators=200,
    max_depth=None,
    min_samples_split=4,
    random_state=42,
    class_weight="balanced",
)
clf.fit(X_train, y_train)
print("Training complete.")

# ── Evaluate ───────────────────────────────────────────────────────────────────
y_pred = clf.predict(X_test)
target_names = [LABEL_MAP[i] for i in sorted(LABEL_MAP)]

print("\n" + "=" * 55)
print("CLASSIFICATION REPORT")
print("=" * 55)
print(classification_report(y_test, y_pred, target_names=target_names))

cv_scores = cross_val_score(clf, X, y, cv=5, scoring="accuracy")
print(f"5-Fold CV Accuracy: {cv_scores.mean():.3f} +/- {cv_scores.std():.3f}")

# ── Save model ─────────────────────────────────────────────────────────────────
os.makedirs("models", exist_ok=True)

with open("models/study_method_model.pkl", "wb") as f:
    pickle.dump(clf, f)

with open("models/label_encoders.pkl", "wb") as f:
    pickle.dump(label_encoders, f)

with open("models/feature_names.pkl", "wb") as f:
    pickle.dump(FEATURE_COLS, f)

print("\nModel saved to models/")
print("Done! You can now run the API with:  py api/app.py")
