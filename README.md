# CyberSentinel-AI 🛡️
### AI-Powered Cybersecurity Threat Detection and Classification Platform

CyberSentinel-AI is an intelligent cybersecurity platform that uses machine learning and deep learning techniques to detect and classify malicious network traffic. It analyzes network traffic patterns and identifies potential cyberattacks through a multi-class classification system.

**Live Demo:** https://dhanush161206--cybersentinel-ai-app-ats3l9.streamlit.app/

**GitHub Repository:** https://github.com/dhanush161206/-CyberSentinel-AI

---

## 🚀 Key Features

- **Multi-Class Threat Detection:** Classifies network traffic into 15 categories.
- **XGBoost Classification:** Uses XGBoost as the primary prediction model.
- **Machine Learning:** Includes Random Forest and XGBoost model development.
- **Deep Learning:** Includes a neural network-based classification model.
- **Explainable AI:** SHAP-based explainability development to understand model predictions.
- **Interactive Dashboard:** Streamlit-based interface with a dark theme.
- **CSV Upload:** Supports uploading network traffic datasets for analysis.
- **Prediction Visualization:** Displays classification results through interactive visualizations.

## 🧠 Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Machine Learning | XGBoost, Random Forest |
| Deep Learning | PyTorch |
| Explainable AI | SHAP |
| Data Processing | Pandas, NumPy |
| Visualization | Plotly, Matplotlib |
| Web Framework | Streamlit |
| Dataset | CIC-IDS2017 |
| Version Control | Git, GitHub |

## 📊 Dataset

This project uses the **CIC-IDS2017** dataset, which contains benign network traffic and multiple types of simulated cyberattacks.

The classification system supports 15 traffic classes:

1. Benign
2. Bot
3. DDoS
4. DoS GoldenEye
5. DoS Hulk
6. DoS Slowhttptest
7. DoS slowloris
8. FTP-Patator
9. Heartbleed
10. Infiltration
11. PortScan
12. SSH-Patator
13. Web Attack - Brute Force
14. Web Attack - SQL Injection
15. Web Attack - XSS

## 📈 Model Performance

The XGBoost model achieved approximately **98.63% accuracy** during the recorded evaluation.

Performance may vary depending on the dataset split and evaluation conditions.

## 🏗️ Project Structure

```text
CyberSentinel-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── models/
    └── cybersentinel_xgboost.json
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/dhanush161206/-CyberSentinel-AI.git
```

### 2. Navigate to the project folder

```bash
cd -CyberSentinel-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## 🌐 Live Deployment

Access the deployed application:

https://dhanush161206--cybersentinel-ai-app-ats3l9.streamlit.app/

## 🎯 Project Objective

The primary objective of CyberSentinel-AI is to demonstrate how artificial intelligence can support network security by identifying suspicious traffic patterns and classifying different types of cyber threats.

## 👨‍💻 Developer

**Dhanush P.**

AI & Machine Learning Engineering Student

GitHub: https://github.com/dhanush161206

---

*CyberSentinel-AI — Building smarter cybersecurity through artificial intelligence.*