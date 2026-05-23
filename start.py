"""
Startup script for Railway deployment.
Generates data and trains the model if not already present,
then starts the Flask app via gunicorn.
"""
import os
import subprocess
import sys

# Work from the directory this file lives in
ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)

# Train model if not already done
if not os.path.exists(os.path.join(ROOT, "models", "study_method_model.pkl")):
    print("No model found — generating data and training...")
    subprocess.run([sys.executable, "generate_data.py"], check=True)
    subprocess.run([sys.executable, "train_model.py"], check=True)
    print("Model ready.")
else:
    print("Model already exists — skipping training.")

# Start gunicorn — point it at api/app.py, module name is app:app
port = os.environ.get("PORT", "5000")
cmd = [
    "gunicorn",
    "api.app:app",          # module path: api/app.py → api.app, Flask instance → app
    "--bind", f"0.0.0.0:{port}",
    "--workers", "1",
    "--timeout", "120",
    "--chdir", ROOT,
]
print(f"Starting gunicorn on port {port}...")
os.execvp("gunicorn", cmd)
