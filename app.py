import gradio as gr
import joblib, numpy as np, re
from bertopic import BERTopic
from model2vec import StaticModel

# Load artifacts from /kaggle/working/artifacts
# (In deployment, place artifacts in same folder)
# ... (reuse predict_sentiment from Cell 15)
import os
import gradio as gr

# ... your model loading and interface code ...

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7860))
    demo.launch(server_name="0.0.0.0", server_port=port)
