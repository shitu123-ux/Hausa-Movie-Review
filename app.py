import os
from pathlib import Path
import joblib
from flask import Flask, request, jsonify

# 1. Create the Flask app BEFORE using it
app = Flask(__name__)

# 2. Base directory of app.py
BASE_DIR = Path(__file__).resolve().parent

def load_pkl(filename):
    """Load a .pkl file from repo root, artifacts/, or result/."""
    for folder in [BASE_DIR, BASE_DIR / "artifacts", BASE_DIR / "result"]:
        path = folder / filename
        if path.exists():
            print(f"Loaded: {path}")
            return joblib.load(path)
    print(f"Warning: {filename} not found, skipping.")
    return None

# 3. Load the actual files in your GitHub repo
ctfidf_vec = load_pkl("ctfidf_vec.pkl")
label_encoder = load_pkl("label_encoder.pkl")
n_topics = load_pkl("n_topics.pkl")
scaler_bert = load_pkl("scaler_bert.pkl")
scaler_ctfidf = load_pkl("scaler_ctfidf.pkl")
scaler_m2v = load_pkl("scaler_m2v.pkl")
term_weights = load_pkl("term_weights.pkl")

# 4. Routes
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "ok",
        "message": "App is running on Render",
        "loaded_files": {
            "ctfidf_vec": ctfidf_vec is not None,
            "label_encoder": label_encoder is not None,
            "n_topics": n_topics is not None,
            "scaler_bert": scaler_bert is not None,
            "scaler_ctfidf": scaler_ctfidf is not None,
            "scaler_m2v": scaler_m2v is not None,
            "term_weights": term_weights is not None,
        }
    })

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")

    if not text:
        return jsonify({"error": "Please provide 'text' in JSON body"}), 400

    # --- PLACE YOUR PREDICTION LOGIC HERE ---
    # Example skeleton (adjust to match how your model computes topics):
    result = {
        "input_text": text,
        "prediction": "prediction_logic_not_implemented_yet"
    }
    return jsonify(result)

# 5. Bind to Render's port (must be at the very bottom)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port, debug=False)
