import gradio as gr
import joblib, numpy as np, re
from bertopic import BERTopic
from model2vec import StaticModel

# Load artifacts from /kaggle/working/artifacts
# (In deployment, place artifacts in same folder)
# ... (reuse predict_sentiment from Cell 15)
