# TalentIQ delivery and QA report

## Status

Completion: 100% of the local build and delivery scope. Source pipeline, analytical database, SQL, KPI module, five-page Streamlit dashboard, ECharts explorer, Excel/CSV outputs, screenshots, QA reports, docs and ZIP are included. Dataset source: public IBM HR Analytics sample mirrored on GitHub and distributed through Kaggle. This is fictional data, not real IBM workforce data; source licensing is not explicit in the mirror. The source is cross-sectional and income currency is not specified.

## Verification

ETL profiling: 1,470 input rows and 35 source columns; zero missing cells and duplicate rows; zero duplicate employee IDs; three departments and nine job roles; 237 attrition cases. Three unit checks passed. SQL script executed and Python/DuckDB workforce KPIs reconcile. All five Streamlit pages rendered in Chrome; filters, reset, empty state and both CSV downloads passed. The ECharts explorer rendered four charts; department and job-role filters were verified. Streamlit and ECharts mobile layouts showed no horizontal overflow. See `Test_Report.md` and `browser_qa.json` for details.

## Delivery

Package: `output/TalentIQ_Final.zip`. Screenshots: `screenshots/`. Published to [JasmanjotSarna/TalentIQ](https://github.com/JasmanjotSarna/TalentIQ) on branch `main` (initial build commit `5f2b2eb13cf1b03e6c2266c9c757cc9d55936a70`). No live deployment was performed.

## Known limitations

- The source does not provide dates, so historical hiring, termination, headcount trends and forecasts are intentionally absent.
- Source income fields have no documented currency or units; values are displayed without a currency symbol.
- Segment differences are descriptive and do not imply causation.
- The public GitHub mirror does not clearly state a separate dataset license. Review the dataset publisher's terms before redistributing the raw CSV publicly.
- Streamlit's built-in browser telemetry/metrics may attempt remote configuration; application analytics itself runs locally.
