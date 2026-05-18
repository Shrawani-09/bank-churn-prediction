\# 🏦 Bank Customer Churn Prediction



An end-to-end data science project predicting which bank customers are likely to leave, built with Python, MySQL, Machine Learning, and deployed as a live web app.



\## 🔴 Live Demo

👉 \[Run the app locally with Streamlit]



\## 📊 Project Overview

Customer churn costs banks millions in lost revenue annually. This project builds a complete ML pipeline that:

\- Identifies customers at risk of leaving (with 85.2% ROC-AUC)

\- Explains WHY each customer is at risk (SHAP explainability)

\- Provides actionable business recommendations per customer

\- Delivers insights through SQL business analysis



\## 🎯 Key Findings

\- \*\*Germany\*\* has 2x the churn rate of France and Spain (32.4%)

\- \*\*Age 46-60\*\* is the highest risk group — 51.1% churn rate

\- \*\*Female customers\*\* churn more than male (25.1% vs 16.5%)

\- \*\*Inactive customers\*\* with single products are highest risk

\- High-value customers (balance >$200K) are being poached by competitors



\## 🛠️ Tech Stack

| Area | Tools |

|------|-------|

| Database | MySQL, MySQL Workbench |

| Data Analysis | Python, Pandas, NumPy |

| Visualisation | Matplotlib, Seaborn |

| Machine Learning | Scikit-learn, XGBoost |

| Explainability | SHAP |

| Web App | Streamlit |

| Version Control | Git, GitHub |



\## 📁 Project Structure

bank-churn-prediction/

├── data/                        Dataset and cleaned CSV

├── notebooks/                   Jupyter notebooks

│   └── EDA\_Churn\_Analysis.ipynb

├── models/                      Saved ML models

│   ├── churn\_model.pkl

│   └── feature\_names.pkl

├── sql/                         SQL business queries

├── app.py                       Streamlit web app

└── load\_data.py                 MySQL data loader



\## 📈 Model Performance

| Model | Accuracy | ROC-AUC | Precision | Recall |

|-------|----------|---------|-----------|--------|

| Logistic Regression | 73.2% | 0.786 | 0.405 | 0.681 |

| Random Forest ✅ | 86.0% | 0.852 | 0.784 | 0.428 |

| XGBoost | 81.9% | 0.833 | 0.549 | 0.624 |



\## 🔍 Top Predictive Features (SHAP)

1\. \*\*Age\*\* — older customers churn significantly more

2\. \*\*Number of products\*\* — single product customers are high risk

3\. \*\*Age × Inactivity\*\* — engineered feature, 3rd most important

4\. \*\*Geography (Germany)\*\* — strongest geographic churn signal

5\. \*\*Credit score\*\* — lower scores correlate with higher churn



\## 🚀 How to Run

```bash

\# Clone the repo

git clone https://github.com/Shrawani-09/bank-churn-prediction.git

cd bank-churn-prediction



\# Install dependencies

pip install -r requirements.txt



\# Run the app

streamlit run app.py

```



\## 💡 Business Impact

Using this model, a bank can:

\- \*\*Identify\*\* the top 20% highest-risk customers each month

\- \*\*Intervene\*\* with targeted retention offers before they leave

\- \*\*Save\*\* an estimated $174,000 per month (based on 174 churners caught × $1,000 avg customer value)

\- \*\*Reduce\*\* wasted retention budget by targeting only flagged customers

