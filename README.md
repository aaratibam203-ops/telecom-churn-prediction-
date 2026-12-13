# ChurnGuard Pro — Streamlit UI Prototype

A fresh, wide-screen telecom churn dashboard with demo data and interactive UI pages.

## Features
- Overview dashboard with KPI cards and charts
- Individual churn-risk preview
- CSV bulk analysis and downloadable results
- Customer directory and segment insights
- Analytics and dataset explorer
- Model performance page with illustrative metrics
- CSV reports and workspace settings

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Create a new GitHub repository and upload all files from this folder.
2. Open Streamlit Community Cloud and connect your GitHub account.
3. Select the repository and set the main file path to `app.py`.
4. Deploy.

## Important
This version is intentionally UI-first. It uses generated sample data and a simple demo scoring formula so every page can be previewed without model files. The prediction values and model metrics are placeholders, not outputs from a trained production model. Connect your trained preprocessing pipeline and model before using it for real customer decisions.
