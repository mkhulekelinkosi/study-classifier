"""
Study Method Classifier — interactive CLI app.

Usage:
    python app.py

The app asks the student a series of questions, runs the trained
Random Forest model, and prints personalised study tips.
"""

import pickle
import numpy as np
import os
import sys
from tips import print_tips

# ── Load model artefacts ───────────────────────────────────────────────────────
MODEL_DIR = "models"

def load_artefacts():
    required = ["study_method_model.pkl", "label_encoders.pkl", "feature_names.pkl"]
    for f in required:
        if not os.path.exists(os.path.join(MODEL_DIR, f)):
            print(f"[ERROR] Missing '{f}'. Run train_model.py first.")
            sys.exit(1)

    with open(os.path.join(MODEL_DIR, "study_method_model.pkl"), "rb") as f:
        model = pickle.load(f)
    with open(os.path.join(MODEL_DIR, "label_encoders.pkl"), "rb") as f:
        label_encoders = pickle.load(f)
    with open(os.path.join(MODEL_DIR, "feature_names.pkl"), "rb") as f:
        feature_names = pickle.load(f)

    return model, label_encoders, feature_names

LABEL_MAP = {0: "Active Recall", 1: "Summarization", 2: "Mind Mapping"}

# ── Question definitions ───────────────────────────────────────────────────────
QUESTIONS = [
    {
        "key": "learning_style",
        "prompt": "How do you best absorb new information?",
        "options": ["Visual", "Auditory", "Reading-Writing", "Kinesthetic"],
    },
    {
        "key": "attention_span_minutes",
        "prompt": "How many minutes can you focus before needing a break? (5–60)",
        "type": "int",
        "min": 5,
        "max": 60,
    },
    {
        "key": "preferred_session_length",
        "prompt": "What is your preferred study session length?",
        "options": ["Short (< 30 min)", "Medium (30–60 min)", "Long (> 60 min)"],
        "map": {"Short (< 30 min)": "Short", "Medium (30–60 min)": "Medium", "Long (> 60 min)": "Long"},
    },
    {
        "key": "subject_type",
        "prompt": "What type of subjects do you mainly study?",
        "options": ["STEM", "Humanities", "Mixed"],
    },
    {
        "key": "self_discipline_score",
        "prompt": "Rate your self-discipline when studying (1 = very low, 10 = very high):",
        "type": "int",
        "min": 1,
        "max": 10,
    },
    {
        "key": "creativity_score",
        "prompt": "Rate your creativity / imagination (1 = very low, 10 = very high):",
        "type": "int",
        "min": 1,
        "max": 10,
    },
    {
        "key": "memory_retention_score",
        "prompt": "How well do you retain information after reading it once? (1 = poorly, 10 = very well):",
        "type": "int",
        "min": 1,
        "max": 10,
    },
    {
        "key": "note_taking_habit",
        "prompt": "How often do you take notes while studying?",
        "options": ["Never", "Sometimes", "Always"],
    },
    {
        "key": "test_performance",
        "prompt": "How would you describe your typical test performance?",
        "options": ["Poor", "Average", "Good"],
    },
    {
        "key": "study_goal",
        "prompt": "What is your primary study goal right now?",
        "options": ["Exam prep", "Deep understanding", "Quick review"],
    },
]

# ── Helpers ────────────────────────────────────────────────────────────────────
def ask_choice(prompt, options):
    print(f"\n{prompt}")
    for i, opt in enumerate(options, 1):
        print(f"  {i}. {opt}")
    while True:
        raw = input("Enter number: ").strip()
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return options[int(raw) - 1]
        print(f"  Please enter a number between 1 and {len(options)}.")

def ask_int(prompt, min_val, max_val):
    print(f"\n{prompt}")
    while True:
        raw = input(f"Enter a number ({min_val}–{max_val}): ").strip()
        if raw.isdigit() and min_val <= int(raw) <= max_val:
            return int(raw)
        print(f"  Please enter a whole number between {min_val} and {max_val}.")

# ── Main interview ─────────────────────────────────────────────────────────────
def collect_student_data():
    print("\n" + "=" * 60)
    print("  STUDENT STUDY METHOD CLASSIFIER")
    print("  Answer a few questions to find your ideal study method.")
    print("=" * 60)

    answers = {}
    for q in QUESTIONS:
        if q.get("type") == "int":
            answers[q["key"]] = ask_int(q["prompt"], q["min"], q["max"])
        else:
            choice = ask_choice(q["prompt"], q["options"])
            # Apply value mapping if present
            answers[q["key"]] = q.get("map", {}).get(choice, choice)

    return answers

# ── Prediction ─────────────────────────────────────────────────────────────────
def predict(answers, model, label_encoders, feature_names):
    row = {}
    for feat in feature_names:
        val = answers[feat]
        if feat in label_encoders:
            val = label_encoders[feat].transform([val])[0]
        row[feat] = val

    X = np.array([[row[f] for f in feature_names]])
    pred_idx = model.predict(X)[0]
    proba = model.predict_proba(X)[0]

    method = LABEL_MAP[pred_idx]
    confidence = proba[pred_idx] * 100

    # Build ranked alternatives
    ranked = sorted(
        [(LABEL_MAP[i], p * 100) for i, p in enumerate(proba)],
        key=lambda x: x[1],
        reverse=True,
    )
    return method, confidence, ranked

# ── Entry point ────────────────────────────────────────────────────────────────
def main():
    model, label_encoders, feature_names = load_artefacts()
    answers = collect_student_data()
    method, confidence, ranked = predict(answers, model, label_encoders, feature_names)

    print(f"\n{'=' * 60}")
    print(f"  RESULT: {method}  (confidence: {confidence:.1f} %)")
    print(f"{'=' * 60}")
    print("\nAll method scores:")
    for name, pct in ranked:
        bar = "█" * int(pct / 5)
        print(f"  {name:<20} {pct:5.1f} %  {bar}")

    print_tips(method)

    print("\nWould you like tips for another method?")
    others = [m for m, _ in ranked[1:]]
    for i, m in enumerate(others, 1):
        print(f"  {i}. {m}")
    print(f"  {len(others) + 1}. No, I'm done")

    raw = input("Enter number: ").strip()
    if raw.isdigit() and 1 <= int(raw) <= len(others):
        print_tips(others[int(raw) - 1])

    print("\nGood luck with your studies!\n")

if __name__ == "__main__":
    main()
