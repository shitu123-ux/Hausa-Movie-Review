---
title: Hausa Movie Review Sentiment Analyzer
emoji: 🎬
colorFrom: blue
colorTo: green
sdk: gradio
app_file: app.py
pinned: false
license: mit
---

# 🎬 Hausa Movie Review Sentiment Analyzer

A Gradio web application that classifies Hausa movie reviews as **Positive** or **Negative** with a confidence score.

## Course Details
- **Course:** COEN 870 – Natural Language Processing
- **Programme:** MSc Artificial Intelligence
- **Department:** Computer Engineering, Ahmadu Bello University, Zaria
- **Author:** Shitu Murtala (P25EGCP8039)

## Pipeline
- **Preprocessing:** Lowercasing, URL/mention removal, Hausa character normalization (`ɓ`, `ɗ`, `ƙ`, `ƴ`, `ʼy`).
- **Features:** TF-IDF + Model2Vec static multilingual embeddings (`minishlab/M2V_multilingual_output`).
- **Classifier:** Support Vector Machine (`SVC`, RBF kernel, balanced class weights).
- **Output:** Sentiment label (`Positive` / `Negative`) and confidence percentage.

## Datasets
- **HausaMovieReview** (Zanga et al., 2025): 5,000 manually annotated Kannywood comments.
- **NollySenti Hausa** (Shode et al., 2023): 500-sample test set for cross-dataset validation.

## Example Inputs
- **Positive:** `Fim din yana da matukar kyau sosai. Labarin yana jan hankali kuma jaruman sun yi rawar gani.`
- **Negative:** `Fim din ba shi da kyau kwata-kwata. Labarin yana da rudani kuma wasan kwaikwayon bai gamsar da ni ba.`

## Files
```text
app.py
requirements.txt
README.md
artifacts/
  ├── svm_cross.pkl
  ├── tfidf_cross.pkl
  ├── scaler_tf_cross.pkl
  ├── scaler_m2v_cross.pkl
  └── label_encoder_cross.pkl