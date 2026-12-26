# AI-powered Security Operations Center simulator

[Explore the notebook](cyber_security_soc.ipynb) · [Try the demo](#try-the-demo) · [Run the experiment](#run-the-experiment) · [MIT license](LICENSE)

Which network flows should an analyst review first? This simulator compares four classifiers on CICIDS2017 traffic, scores each flow as benign or attack, and turns flagged predictions into an alert queue. The saved simulation raised **217 alerts from 1,000 sampled flows**.

![LightGBM and XGBoost both reported 0.9999 F1. Training and predictions took 41.5 and 44.7 seconds respectively. CatBoost took 59.7 seconds and Random Forest took 387.6 seconds.](model-comparison.svg)

LightGBM and XGBoost tied on F1 to four decimal places. LightGBM finished about three seconds sooner in this run. The notebook selected it by test ROC AUC. Timing depends on the hardware and data.

## Try the demo

Run the [offline demo](demo.py) with Python 3. It reads the notebook's saved comparison and applies the alert rules to scores you supply. No dataset or ML packages are needed.

```sh
git clone https://github.com/s-youssefelsaid/cyber-security-soc.git
cd cyber-security-soc
python demo.py --score 0.50 0.84 0.96
```

| Example attack score | Queue decision | Reason |
| ---: | --- | --- |
| 0.50 | No alert | Below the displayed cutoff of 0.762 |
| 0.84 | High | Clears the cutoff and stays below 0.90 |
| 0.96 | Critical | Reaches the critical band at 0.90 |

All 217 alerts in the saved simulation landed in the critical band. The examples above show how other scores behave. The classifier predicts **benign or attack**. Attack names, addresses, ports and timestamps in the queue are simulated context. Isolation Forest supplies a separate anomaly score.

## From traffic records to alerts

| Stage | Saved CICIDS2017 run |
| --- | --- |
| Prepare | Read 1,000,000 rows, remove 82 duplicates and build 50 numeric features. |
| Split | Assign 722,440 flows to training, 127,490 to validation and 149,988 to testing. |
| Train | Fit a robust scaler on training data, apply SMOTE to training rows and compare four supervised models. |
| Review | Score a sample of 1,000 test flows and export the flagged rows to `soc_alerts_report.csv`. |

**How to read the scores.** The chart shows F1 from each classifier's default predictions. The simulator uses a separately tuned alert cutoff. Model selection and cutoff tuning both used test data, so these are exploratory results. A stronger benchmark would fit preprocessing on training rows, select the model and cutoff on validation data and evaluate once on fresh traffic.

## Run the experiment

Use Python 3.12 from the cloned directory. On Windows, activate the environment with `.venv\Scripts\activate`.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m notebook cyber_security_soc.ipynb
```

- **Recorded dataset.** Put [the cleaned CICIDS2017 CSV](https://www.kaggle.com/datasets/ericanacletoribeiro/cicids2017-cleaned-and-preprocessed) in `data/` by itself. The notebook also accepts a `SOC_DATA_DIR` folder or Kaggle inputs. Confirm the selected CSV before training.
- **Synthetic example.** Leave the input folder empty to generate 150,000 simulated rows. Results from this mode will differ from the recorded benchmark.
- **Outputs.** Run the cells in order to produce evaluation charts, model files, a scaler, feature names, a threshold and the alert CSV in the working directory. The sampled flows and generated queue details can vary.

The original CICIDS2017 dataset comes from the Canadian Institute for Cybersecurity at the University of New Brunswick.
