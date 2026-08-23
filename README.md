# AI-Powered Security Operations Center (SOC) Simulator

An intelligent network threat detection and response system that simulates a
Security Operations Center. The project uses machine learning (Random Forest,
XGBoost, LightGBM, CatBoost) to classify network traffic as benign or one of
several attack types (DoS, DDoS, PortScan, Brute Force, Web Attacks,
Infiltration, Bot, etc.), and generates a prioritized SOC alerts feed.

## Features

- Automatic dataset discovery, with a synthetic cybersecurity traffic
  generator fallback (based on CICIDS2017-style features) when no dataset is
  available.
- Exploratory data analysis with a custom dark "SOC dashboard" visual theme.
- Preprocessing pipeline: encoding, scaling, class imbalance handling (SMOTE).
- Multiple ML models trained and compared (Random Forest, XGBoost, LightGBM,
  CatBoost, Voting Classifier) plus Isolation Forest for anomaly detection.
- Model evaluation: accuracy, F1, precision, recall, ROC AUC, PR AUC,
  cross-validation, confusion matrix, threshold tuning.
- Automated SOC alert generation with severity levels (Critical/High/Medium/Low)
  and a final alerts report exported to CSV.

## Dataset

The notebook is built around the [CICIDS2017 cleaned and preprocessed
dataset](https://www.kaggle.com/datasets/ericanacletoribeiro/cicids2017-cleaned-and-preprocessed).
If the dataset isn't present locally, the notebook automatically falls back to
a generated synthetic dataset with comparable statistical properties, so the
notebook runs end-to-end out of the box.

## Project Structure

```
.
├── cyber_security_soc.ipynb   # Main notebook (EDA, modeling, SOC alerts)
├── requirements.txt           # Python dependencies
├── README.md
├── LICENSE
└── .gitignore
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. (Optional) Add the dataset

Download the CICIDS2017 cleaned dataset from Kaggle and place the CSV file
under a local `data/` folder, then update `DATASET_PATH` at the top of the
notebook. If skipped, the notebook will generate a synthetic dataset
automatically.

### 4. Run the notebook

```bash
jupyter notebook cyber_security_soc.ipynb
```

## Results Summary

| Metric | Value |
|---|---|
| Best Model | LightGBM |
| Test Accuracy | ~1.00 |
| Test F1 Score | ~0.9999 |
| Test ROC AUC | ~1.00 |
| Isolation Forest ROC | ~0.63 |
| Total SOC Alerts Generated | 217 |

> Note: Reported metrics come from a run on the CICIDS2017 dataset (or
> synthetic data if unavailable) and may vary between runs.

## Tech Stack

- Python 3.12
- pandas, NumPy
- scikit-learn, XGBoost, LightGBM, CatBoost
- imbalanced-learn (SMOTE)
- Matplotlib, Seaborn, Plotly

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## Acknowledgements

- CICIDS2017 dataset by the Canadian Institute for Cybersecurity, University of New Brunswick.
