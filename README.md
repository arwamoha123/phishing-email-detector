# 🛡️ Phishing Email Detector

A machine learning system that classifies emails as **phishing** or **safe**, combining NLP text analysis with security-focused features, served through an interactive Streamlit app that explains each verdict.

## Highlights
- **98.5% accuracy** and **98.6% phishing recall** on 3,508 test emails
- Extracts security indicators: links, raw-IP URLs, urgency and tempting words
- Explains every verdict with a list of red flags
- Compares Logistic Regression and Linear SVM

## Dataset
[Phishing Email Detection](https://www.kaggle.com/datasets/subhajournal/phishingemails) (Kaggle) – 18,650 emails.
After removing 16 empty and 1,097 duplicate emails: **17,537 emails** (10,979 safe, 6,558 phishing).

## Approach
1. `explore.py` – data exploration
2. `clean.py` – cleaning and security feature extraction
3. `train.py` – TF-IDF (words and word pairs) + scaled security features, stratified 80/20 split, balanced class weights
4. `app.py` – Streamlit interface

## Results (test set: 3,508 emails)

| Model | Accuracy | Phishing Recall | Missed Phishing | False Alarms |
|---|---|---|---|---|
| Logistic Regression | 98.1% | 98.6% | 18 | 50 |
| **Linear SVM** | **98.5%** | **98.6%** | 19 | **33** |

**Linear SVM was selected**: it catches phishing just as well while raising 34% fewer false alarms, which reduces alert fatigue for security teams.

## Key Finding
Not every common assumption held in this data. Safe emails contained **more** links on average than phishing emails (1.04 vs 0.30), while urgency words were about **3x denser** in phishing emails. This shows why security features should be validated against data, not assumed.

## How to Run
```bash
pip install -r requirements.txt
# Download Phishing_Email.csv from Kaggle into this folder
python clean.py
python train.py
streamlit run app.py
```

## Tech Stack
Python · pandas · scikit-learn · Streamlit

## Limitations
- English emails only
- Analyzes email text only (no headers, sender domain or attachments)
- Performance may differ on emails unlike this dataset