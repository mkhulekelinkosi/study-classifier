"""
Generate synthetic student data for study method classification.

Study Methods:
  0 - Active Recall
  1 - Summarization
  2 - Mind Mapping

Classification logic (rule-based labeling for synthetic data):
  - Active Recall:   high self-discipline, good memory retention, exam-prep focused
  - Summarization:   reading-writing learners, always takes notes, humanities/mixed
  - Mind Mapping:    visual learners, high creativity, STEM or mixed, kinesthetic
"""

import numpy as np
import pandas as pd
import os

np.random.seed(42)
N = 1000  # number of synthetic students

# ── Categorical pools ──────────────────────────────────────────────────────────
learning_styles       = ["Visual", "Auditory", "Reading-Writing", "Kinesthetic"]
session_lengths       = ["Short", "Medium", "Long"]
subject_types         = ["STEM", "Humanities", "Mixed"]
note_taking_habits    = ["Never", "Sometimes", "Always"]
test_performances     = ["Poor", "Average", "Good"]
study_goals           = ["Exam prep", "Deep understanding", "Quick review"]

# ── Raw feature generation ─────────────────────────────────────────────────────
data = {
    "learning_style":          np.random.choice(learning_styles, N),
    "attention_span_minutes":  np.random.randint(5, 61, N),
    "preferred_session_length": np.random.choice(session_lengths, N),
    "subject_type":            np.random.choice(subject_types, N),
    "self_discipline_score":   np.random.randint(1, 11, N),
    "creativity_score":        np.random.randint(1, 11, N),
    "memory_retention_score":  np.random.randint(1, 11, N),
    "note_taking_habit":       np.random.choice(note_taking_habits, N),
    "test_performance":        np.random.choice(test_performances, N),
    "study_goal":              np.random.choice(study_goals, N),
}

df = pd.DataFrame(data)

# ── Rule-based label assignment ────────────────────────────────────────────────
def assign_label(row):
    score_ar  = 0  # Active Recall
    score_sum = 0  # Summarization
    score_mm  = 0  # Mind Mapping

    # Active Recall signals
    if row["self_discipline_score"] >= 7:        score_ar += 2
    if row["memory_retention_score"] >= 7:       score_ar += 2
    if row["study_goal"] == "Exam prep":         score_ar += 3
    if row["test_performance"] == "Good":        score_ar += 1
    if row["attention_span_minutes"] >= 30:      score_ar += 1
    if row["learning_style"] == "Auditory":      score_ar += 1

    # Summarization signals
    if row["learning_style"] == "Reading-Writing":     score_sum += 3
    if row["note_taking_habit"] == "Always":           score_sum += 3
    if row["subject_type"] in ("Humanities", "Mixed"): score_sum += 2
    if row["study_goal"] == "Deep understanding":      score_sum += 2
    if row["preferred_session_length"] == "Long":      score_sum += 1

    # Mind Mapping signals
    if row["learning_style"] in ("Visual", "Kinesthetic"): score_mm += 3
    if row["creativity_score"] >= 7:                   score_mm += 3
    if row["subject_type"] in ("STEM", "Mixed"):       score_mm += 2
    if row["study_goal"] == "Quick review":            score_mm += 1
    if row["note_taking_habit"] == "Sometimes":        score_mm += 1
    if row["attention_span_minutes"] <= 25:            score_mm += 1

    scores = [score_ar, score_sum, score_mm]
    return int(np.argmax(scores))

df["study_method"] = df.apply(assign_label, axis=1)

# Add ~10 % label noise to make the dataset realistic
noise_idx = np.random.choice(df.index, size=int(0.10 * N), replace=False)
df.loc[noise_idx, "study_method"] = np.random.randint(0, 3, size=len(noise_idx))

# ── Save ───────────────────────────────────────────────────────────────────────
os.makedirs("data", exist_ok=True)
df.to_csv("data/students.csv", index=False)
print(f"Dataset saved → data/students.csv  ({N} rows)")
print(df["study_method"].value_counts().rename({0: "Active Recall", 1: "Summarization", 2: "Mind Mapping"}))
