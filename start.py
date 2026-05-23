"""
Startup script for Railway deployment.
Generates data and trains the model if not already present,
then starts the Flask app via gunicorn.
"""
import os
import subprocess
import sys

# Train model if not already done
if not os.path.exists("models/study_method_model.pkl"):
    print("No model found — generating data and training...")
    subprocess.run([sys.executable, "generate_data.py"], check=True)
    subprocess.run([sys.executable, "train_model.py"], check=True)
    print("Model ready.")
else:
    print("Model already exists — skipping training.")

# Start gunicorn
port = os.environ.get("PORT", "5000")
os.execvp("gunicorn", [
    "gunicorn",
    "--chdir", "api",
    "--bind", f"0.0.0.0:{port}",
    "--workers", "2",
    "--timeout", "120",
    "app:app"
])
