"""
Flask server for the Study Method Classifier.
Serves the frontend UI AND the REST API from one server,
so there are no CORS / file:// issues.

Visit: http://localhost:5000
"""

from flask import Flask, request, jsonify, send_from_directory
import pickle
import numpy as np
import os
import sys

# Allow importing tips from parent directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from tips import TIPS

# Point Flask at the frontend folder for static files
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "..", "frontend")

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")

MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "models")
LABEL_MAP = {0: "Active Recall", 1: "Summarization", 2: "Mind Mapping"}

# ── Load model artefacts once at startup ──────────────────────────────────────
def load_artefacts():
    paths = {
        "model":    os.path.join(MODEL_DIR, "study_method_model.pkl"),
        "encoders": os.path.join(MODEL_DIR, "label_encoders.pkl"),
        "features": os.path.join(MODEL_DIR, "feature_names.pkl"),
    }
    missing = [k for k, p in paths.items() if not os.path.exists(p)]
    if missing:
        return None, None, None, f"Missing model files: {missing}. Run train_model.py first."

    with open(paths["model"], "rb") as f:
        model = pickle.load(f)
    with open(paths["encoders"], "rb") as f:
        label_encoders = pickle.load(f)
    with open(paths["features"], "rb") as f:
        feature_names = pickle.load(f)

    return model, label_encoders, feature_names, None

model, label_encoders, feature_names, load_error = load_artefacts()

# ── Serve the frontend ─────────────────────────────────────────────────────────
@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")

# ── API: health check ──────────────────────────────────────────────────────────
@app.route("/api/health", methods=["GET"])
def health():
    if load_error:
        return jsonify({"status": "degraded", "error": load_error}), 503
    return jsonify({"status": "ok", "model_loaded": model is not None})

# ── API: classify ──────────────────────────────────────────────────────────────
@app.route("/api/classify", methods=["POST"])
def classify():
    if load_error:
        return jsonify({"error": load_error}), 503

    data = request.get_json(force=True)
    answers = data.get("answers", {})

    missing = [f for f in feature_names if f not in answers]
    if missing:
        return jsonify({"error": f"Missing fields: {missing}"}), 400

    try:
        row = []
        for feat in feature_names:
            val = answers[feat]
            if feat in label_encoders:
                val = label_encoders[feat].transform([val])[0]
            row.append(val)

        X = np.array([row])
        pred_idx = int(model.predict(X)[0])
        proba = model.predict_proba(X)[0].tolist()

        scores = [
            {"method": LABEL_MAP[i], "probability": round(p * 100, 1)}
            for i, p in enumerate(proba)
        ]
        scores.sort(key=lambda x: x["probability"], reverse=True)

        return jsonify({
            "method":     LABEL_MAP[pred_idx],
            "confidence": round(proba[pred_idx] * 100, 1),
            "scores":     scores,
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ── API: tips ──────────────────────────────────────────────────────────────────
@app.route("/api/tips/<path:method_name>", methods=["GET"])
def get_tips(method_name):
    info = TIPS.get(method_name)
    if not info:
        return jsonify({"error": f"No tips for '{method_name}'"}), 404
    return jsonify(info)

# ── API: list methods ──────────────────────────────────────────────────────────
@app.route("/api/methods", methods=["GET"])
def get_methods():
    return jsonify({"methods": list(TIPS.keys())})

# ── Run ────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import socket
    port = int(os.environ.get("PORT", 5000))
    hostname = socket.gethostname()
    try:
        local_ip = socket.gethostbyname(hostname)
    except Exception:
        local_ip = "localhost"
    print("\n  Study Method Classifier is running!")
    print(f"  Local machine : http://localhost:{port}")
    print(f"  Other devices : http://{local_ip}:{port}\n")
    app.run(host="0.0.0.0", port=port, debug=False)
