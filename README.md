# 🏦 Bank Customer Churn Prediction

> Predicting which bank customers will leave — before they do.

![Python](https://img.shields.io/badge/Python-3.13-blue) ![MySQL](https://img.shields.io/badge/Database-MySQL-orange) ![ML](https://img.shields.io/badge/ML-Random%20Forest-green) ![Streamlit](https://img.shields.io/badge/App-Streamlit-red)

---

## 🚀 What This Project Does

A bank loses **20% of its customers every year**. This end-to-end project predicts which customers are about to leave — and tells the business exactly why, so they can act before it's too late.

---

## 🎯 Key Business Findings

| Insight | Finding |
|---------|---------|
| 🇩🇪 Highest churn country | Germany — 32.4% churn rate |
| 👴 Highest risk age group | Age 46-60 — 51.1% churn rate |
| 👩 Gender gap | Women churn 52% more than men |
| 💰 Revenue at risk | High balance customers being poached |
| 📉 Biggest protective factor | Having multiple products |

---

## 📈 Model Results

| Model | ROC-AUC | Accuracy |
|-------|---------|----------|
| Logistic Regression | 0.786 | 73.2% |
| **Random Forest ✅** | **0.852** | **86.0%** |
| XGBoost | 0.833 | 81.9% |

---

## 🛠️ Tech Stack

`Python` `MySQL` `Pandas` `Scikit-learn` `XGBoost` `SHAP` `Streamlit` `Git`

---

## 🔍 Top Features (SHAP Explainability)

1. 🥇 **Age** — older customers churn significantly more
2. 🥈 **Number of products** — single product = high risk
3. 🥉 **Age x Inactivity** — custom engineered feature
4. 🌍 **Germany** — strongest geographic signal
5. 💳 **Credit score** — lower score = higher churn risk

---

## 💡 Business Impact

The model can save an estimated **$174,000/month** by identifying at-risk customers early and triggering targeted retention campaigns.

---

## 🚀 How to Run

    git clone https://github.com/Shrawani-09/bank-churn-prediction.git
    cd bank-churn-prediction
    pip install -r requirements.txt
    streamlit run app.py
