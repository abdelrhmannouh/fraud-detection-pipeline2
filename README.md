# Fraud Detection & Customer Scoring Toolkit

This repository contains a lightweight toolkit for basic transactional fraud analysis and customer scoring. It provides data loading and validation utilities, feature engineering helpers, simple customer scoring, anomaly/risk detection, and CSV report generation.

**Key capabilities:**
- Load and validate transaction datasets
- Build transaction-level and rolling features
- Compute per-customer scores and display reports
- Detect anomalous transaction amounts using z-scores and classify risk bands
- Export flagged transactions and risky customer reports as CSV

**Quick start**

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the interactive CLI:

```powershell
python main.py
```

The program will show a menu where you can load a CSV dataset, run cleaning and feature steps, compute customer scores, flag suspicious transactions, and export reports.

**Expected input CSV format**

The datastore expects a CSV with the following columns (in this exact order):

- `step`, `type`, `amount`, `nameOrig`, `oldbalanceOrg`, `newbalanceOrig`, `nameDest`, `oldbalanceDest`, `newbalanceDest`, `isFraud`, `isFlaggedFraud`

If the format doesn't match the expected columns, `datastore.clean_validate()` will print an "Invalid Data Formate" message and the dataset should be adjusted.

**Project structure**

- `main.py` — Interactive menu and orchestration of processing steps.
- `requirements.txt` — Python dependencies.
- `GeneratedReports/` — Default output folder where CSV reports are saved (e.g., `Flagged.csv`, `customer_risk.csv`).
- `src/dataclass.py` — `datastore` class: load, clean, and summary utilities.
- `src/Features.py` — `FeatureEngineer` class: transaction counts, summaries, daily velocity, rolling stats.
- `src/CustomerScore.py` — `CustomerScore` class: builds per-customer scoring based on counts, amounts, velocity and optional rolling stats.
- `src/sus.py` — `RiskAnalyzer` class: computes z-scores, marks anomalies, and assigns risk bands.
- `src/Generatereports.py` — `GenerateReports` class: writes `Flagged.csv` and `customer_risk.csv` to an output directory.

**How to use (example flow)**

1. Start `main.py`.
2. Choose `1` and provide the path to your dataset CSV.
3. Optionally run `2` to clean/validate, `3` to build features, and `4` to compute customer scores.
4. Use `5` to compute z-scores and view suspicious customers.
5. Use `6` to export `Flagged.csv` (flagged transactions) or `customer_risk.csv` (customers with `Critical` risk band).

**Tuning and configuration**

- Adjust z-score sensitivity by creating `RiskAnalyzer(z_threshold=VALUE)` in code before running report generation.
- Enable rolling statistics in `CustomerScore` by passing `enable_rolling=True` and adjusting `rolling_window`.
- Change the output directory when creating `GenerateReports(df, analyzer, output_dir="your/path")`.

**Notes & limitations**

- This project is intended as a lightweight analysis/demo toolkit — not production-ready fraud detection.
- The simple z-score anomaly detection assumes a roughly Gaussian distribution of transaction amounts; consider robust, domain-specific methods for production.
- Input validation is minimal; ensure CSV schema and datatypes are correct before processing.

**Next steps (suggested)**

- Add unit tests for each module and validation for edge cases.
- Add configuration via CLI args or a config file to avoid interactive prompts for automation.
- Improve anomaly detection (robust scaling, time-windowed baselines, model-based detection).

If you want, I can also: generate an example dataset, add unit tests, or wire simple CLI arguments for non-interactive runs.

