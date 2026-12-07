# TalentIQ · Workforce Intelligence

TalentIQ is a local Streamlit analytics application for exploring a fictional HR sample. It includes a Pandas ETL, DuckDB model and SQL analytics, reusable KPIs, Excel/CSV exports, and a standalone ECharts explorer.

## Dataset and limits

The sample is IBM HR Analytics Employee Attrition & Performance, distributed publicly on [Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset) and mirrored in [GitHub](https://github.com/IamVasil/IBM-HR-Analytics-Employee-Attrition-Performance/blob/main/WA_Fn-UseC_-HR-Employee-Attrition.csv). The data describes 1,470 fictional employees and is not IBM's real workforce. The public mirror does not supply a clear standalone license statement; review Kaggle/source terms before redistributing the raw CSV. Source schema: 35 fields spanning demographics, department/role, income, satisfaction, overtime, performance and tenure.

There are no dates, so this project does not infer hiring, exits or historical headcount. Income currency and units are undocumented, so charts omit currency symbols. Observed segment rates do not establish causation.

The raw source CSV and generated row-level data files are excluded from this public repository because the source mirror does not clearly state a redistribution license. Before running ETL from a fresh clone, download `WA_Fn-UseC_-HR-Employee-Attrition.csv` from the dataset source above and save it under `data/raw/` with that exact filename. See `data/raw/README.md`.

## Run locally

```powershell
python -m pip install -r requirements.txt
python -m src.etl
python -m streamlit run app.py
```

Open http://localhost:8501. The app exposes five views and global filters in the sidebar. `python -m unittest discover -s tests` runs the data and KPI checks.

## Outputs

- `data/processed/employees_clean.csv` · validated and derived employee table
- `data/processed/talentiq.duckdb` · Fact_Employee and four dimensions
- `data/processed/data_quality_report.json` · source profiling and quality checks
- `data/exports/TalentIQ_HR_Analytics.xlsx` · employees, quality summary and data dictionary
- `sql/analytics.sql` · SQL examples and analytics
- `custom_visual/javascript/` · standalone responsive ECharts explorer with a local ECharts bundle; serve the project root over HTTP and open its index.html after ETL

Detailed QA and delivery notes: `reports/Delivery_Report.md`, `reports/Test_Report.md`, `reports/Dashboard_Functionality_Report.md`, and `reports/data_quality_report.md`.
