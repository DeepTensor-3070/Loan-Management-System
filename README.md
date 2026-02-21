# 🏦 Loan Management System — Fraud Detection using Machine Learning

A multi-model machine learning system for **Credit Scoring**, **Fake Income Detection**, and **Loan Fraud Identification**, designed to automate and secure the loan approval pipeline.

---

## 📌 Overview

Banks and fintech companies receive thousands of loan applications daily. Manual verification is time-consuming, expensive, and prone to errors — creating opportunities for fraud via fake income documents, false employment details, and manipulated transaction histories.

This project builds an intelligent, automated loan fraud detection engine using Machine Learning that analyzes applicant data and identifies high-risk profiles efficiently.

---

## 🎯 Objectives

The system is built around **three independent ML models** working together through a unified decision engine:

| Model | Algorithm | Output |
|---|---|---|
| Fake Income Detection | XGBoost | Fake / Genuine Income Flag |
| Loan Fraud Detection | XGBoost | Fraud / Legitimate Applicant |
| Credit Score Classification | XGBoost | Low / Medium / High Risk |

---

## 📂 Project Structure

```
Loan-Management-System/
│
├── data/                         # Synthetic dataset (CSV)
│
├── notebooks/                    # EDA & experimentation notebooks
│
├── models/                       # Trained model files (.joblib)
│   ├── fake_income_model.joblib
│   ├── fraud_detection_model.joblib
│   └── credit_score_model.joblib
│
├── src/
│   ├── preprocessing.py          # Data cleaning & feature engineering
│   ├── train_fake_income.py      # Fake income model training
│   ├── train_fraud.py            # Fraud detection model training
│   ├── train_credit_score.py     # Credit score model training
│   └── predict.py                # Unified prediction pipeline
│
├── requirements.txt
└── README.md
```

---

## 🗂️ Dataset

- **Source:** Synthetic dataset generated using Python (`Faker`, `NumPy`)
- **Size:** 10,000+ records — mix of genuine and fraudulent profiles
- **Designed to mimic:** Real-world Indian loan applicants

**Key Features:**

| Category | Features |
|---|---|
| Personal | Age, Education, City |
| Financial | Monthly Income, Loan Amount |
| Employment | Job Type, Experience |
| Transactions | Frequency, Anomalies |
| Target Variables | Credit Score, Fake Income Flag, Fraud Flag |

---

## ⚙️ Feature Engineering

Custom features were engineered to capture behavioral fraud signals:

- **Income-to-Loan Ratio** — detects over-leveraged applications
- **Employment Stability Score** — measures job consistency
- **Transaction Consistency Index** — flags irregular spending patterns
- **Credit Utilization Ratio** — highlights abnormal credit behavior

---

## 🧠 Model Architecture & Decision Engine

```
Applicant Data Input
        │
        ▼
┌─────────────────────┐
│  Credit Score Model │  ──→  Low / Medium / High
└─────────────────────┘
        │
        ▼
┌──────────────────────────┐
│  Fake Income Validator   │  ──→  Genuine / Fake
└──────────────────────────┘
        │
        ▼
┌───────────────────────────┐
│  Fraud Detection Model    │  ──→  Fraud Probability (0–1)
└───────────────────────────┘
        │
        ▼
┌────────────────────────────────────────┐
│           Decision Engine              │
│  Fraud Prob > Threshold  →  REJECT     │
│  Risk Score Low          →  APPROVE    │
│  Otherwise               →  MANUAL REVIEW │
└────────────────────────────────────────┘
```

**Why XGBoost?**
- Handles imbalanced datasets effectively
- Captures non-linear relationships in financial data
- Proven performance on tabular data

---

## 📊 Model Performance

| Metric | Value |
|---|---|
| Recall (Fraud Detection) | **96%** |
| Precision | **89%** |
| ROC-AUC | **0.94** |

> High Recall is prioritized — missing a fraudulent application is far more costly than a false alarm.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python |
| ML Models | Scikit-learn, XGBoost |
| Data Processing | Pandas, NumPy |
| Model Storage | Joblib |
| API (optional) | Flask |

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/DeepTensor-3070/Loan-Management-System.git
cd Loan-Management-System
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Train the Models
```bash
python src/train_fake_income.py
python src/train_fraud.py
python src/train_credit_score.py
```

### 4. Run Predictions
```bash
python src/predict.py
```

---

## 🧪 Preprocessing Steps

- Handling missing values
- Outlier treatment
- Encoding categorical variables
- Feature scaling
- Class imbalance handling via weighted loss functions

---

## 📈 Business Impact

- ✅ Automated fraud screening — no manual bottleneck
- ✅ Reduced loan decision time from minutes to milliseconds
- ✅ Potential fraud loss reduction of **30–40%**
- ✅ Scalable, production-ready decision engine
- ✅ Consistent and unbiased decisions

---

## ⚠️ Limitations

- Uses a **synthetic dataset** — not trained on real bank data
- Limited behavioral signals (no real-time transaction stream)

---

## 🔮 Future Enhancements

- Real-time transaction monitoring
- Deep learning models for complex pattern detection
- Explainable AI (SHAP / LIME) for decision transparency
- Document OCR verification integration
- Cloud deployment (AWS / GCP)

---

## 📄 License

This project is for educational and portfolio purposes.

---

> Built as an end-to-end ML decision engine for intelligent loan management — combining risk modeling, fraud detection, and explainable business logic.

<div align="center">
  Made by ❤️ DeepTensor
</div>