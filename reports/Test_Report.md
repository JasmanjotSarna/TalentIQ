# Automated test report

Date: 2026-12-07

- `test_data_shape_and_uniqueness`: PASS — 1,470 cleaned records, unique employee numbers, no nulls.
- `test_attrition_reconciliation`: PASS — 237 attrition, 1,233 retained, Python rate matches 237/1,470.
- `test_derived_groups`: PASS — no missing age, salary or tenure segments.
- DuckDB SQL suite: PASS — `sql/analytics.sql` executed; SQL row, attrition, retained count, average and median income reconcile with the Python KPI module.
- Browser pages: PASS — five Streamlit views loaded in Chrome; no browser page exceptions.
- Interactive filter: PASS — Sales-only returns 446 employees and 92 attrition cases; reset restores 1,470.
- Empty state: PASS — clearing Department shows the no-match message.
- Downloads: PASS — filtered employee CSV and segment summary CSV were downloaded.
- ECharts: PASS — local explorer responds HTTP 200, renders four charts, no browser page exceptions.
- Responsive layout: PASS — Streamlit and ECharts mobile views have no horizontal overflow.

Console note: Streamlit attempted its built-in metrics configuration fetch, which the restricted network blocked; there were no application page exceptions. Browser evidence: `browser_qa.json`. Reconciliation: `sql_reconciliation.json`. KPI values: `kpi_calculation_report.json`.
