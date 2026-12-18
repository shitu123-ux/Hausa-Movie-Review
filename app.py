from pathlib import Path
import joblib

BASE_DIR = Path(__file__).resolve().parent

ctfidf_vec = joblib.load(BASE_DIR / "ctfidf_vec.pkl")
label_encoder = joblib.load(BASE_DIR / "label_encoder.pkl")
n_topics = joblib.load(BASE_DIR / "n_topics.pkl")
scaler_bert = joblib.load(BASE_DIR / "scaler_bert.pkl")
scaler_ctfidf = joblib.load(BASE_DIR / "scaler_ctfidf.pkl")
scaler_m2v = joblib.load(BASE_DIR / "scaler_m2v.pkl")
term_weights = joblib.load(BASE_DIR / "term_weights.pkl")
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
