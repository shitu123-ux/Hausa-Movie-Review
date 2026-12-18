import os
import re
import joblib
import numpy as np
import gradio as gr
from model2vec import StaticModel

# 1. LOAD MODEL FILES (use relative paths, not /kaggle/...)
# Example — replace with the exact filenames you uploaded to GitHub:
clf = joblib.load("artifacts/sentiment_model.joblib")  # or whatever your joblib file is named
embedding_model = StaticModel.from_pretrained("artifacts/model2vec_model")  # if used

# 2. DEFINE PREDICTION FUNCTION (copy from your Kaggle Cell 15)
def predict_sentiment(text):
    # ... your preprocessing + embedding + model prediction code ...
    return prediction  # or label + confidence

# 3. CREATE GRADIO INTERFACE (this defines `demo`)
demo = gr.Interface(
    fn=predict_sentiment,
    inputs=gr.Textbox(label="Movie Review"),
    outputs=gr.Textbox(label="Sentiment"),
    title="Hausa Movie Review Sentiment"
)

# 4. LAUNCH ON RENDER'S PORT
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7860))
    demo.launch(server_name="0.0.0.0", server_port=port)
