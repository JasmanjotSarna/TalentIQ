from pathlib import Path
import json
import pandas as pd
import duckdb

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv'
PROCESSED = ROOT / 'data/processed'
EXPORTS = ROOT / 'data/exports'

NUMERIC = ['Age','DailyRate','DistanceFromHome','Education','EmployeeCount','EmployeeNumber','EnvironmentSatisfaction','HourlyRate','JobInvolvement','JobLevel','JobSatisfaction','MonthlyIncome','MonthlyRate','NumCompaniesWorked','PercentSalaryHike','PerformanceRating','RelationshipSatisfaction','StandardHours','StockOptionLevel','TotalWorkingYears','TrainingTimesLastYear','WorkLifeBalance','YearsAtCompany','YearsInCurrentRole','YearsSinceLastPromotion','YearsWithCurrManager']

def transform(path=RAW):
    df = pd.read_csv(path)
    profile = {'source_rows': int(len(df)), 'source_columns': int(len(df.columns)), 'missing_cells': int(df.isna().sum().sum()), 'duplicate_rows': int(df.duplicated().sum()), 'duplicate_employee_numbers': int(df.EmployeeNumber.duplicated().sum())}
    df = df.drop_duplicates(subset='EmployeeNumber').copy()
    for col in NUMERIC:
        df[col] = pd.to_numeric(df[col], errors='raise').astype('int64')
    df['AttritionFlag'] = df.Attrition.eq('Yes').astype('int8')
    df['AgeGroup'] = pd.cut(df.Age, [0,25,35,45,55,100], labels=['Under 25','25–34','35–44','45–54','55+'], right=False).astype(str)
    df['SalaryBand'] = pd.cut(df.MonthlyIncome, [0,3000,6000,10000,15000,float('inf')], labels=['Under 3k','3k–5.9k','6k–9.9k','10k–14.9k','15k+'], right=False).astype(str)
    df['TenureGroup'] = pd.cut(df.YearsAtCompany, [-1,1,3,5,10,100], labels=['0–1 year','2–3 years','4–5 years','6–10 years','10+ years'], right=True).astype(str)
    profile.update({'clean_rows': int(len(df)), 'clean_columns': int(len(df.columns)), 'attrition_count': int(df.AttritionFlag.sum()), 'departments': int(df.Department.nunique()), 'job_roles': int(df.JobRole.nunique()), 'monthly_income_min': int(df.MonthlyIncome.min()), 'monthly_income_median': float(df.MonthlyIncome.median()), 'monthly_income_max': int(df.MonthlyIncome.max()), 'age_min': int(df.Age.min()), 'age_max': int(df.Age.max()), 'tenure_min': int(df.YearsAtCompany.min()), 'tenure_max': int(df.YearsAtCompany.max()), 'categorical_unique': {c: int(df[c].nunique()) for c in ['Department','JobRole','Attrition','OverTime']}, 'notes': ['Cross-sectional sample; no hire/exit dates or historical trend inference.', 'Income units and currency are undocumented.']})
    profile['department_distribution'] = {str(k): int(v) for k,v in df.Department.value_counts().items()}
    profile['job_role_distribution'] = {str(k): int(v) for k,v in df.JobRole.value_counts().items()}
    profile['attrition_distribution'] = {str(k): int(v) for k,v in df.Attrition.value_counts().items()}
    profile['overtime_distribution'] = {str(k): int(v) for k,v in df.OverTime.value_counts().items()}
    profile['job_satisfaction_distribution'] = {str(k): int(v) for k,v in df.JobSatisfaction.value_counts().sort_index().items()}
    profile['environment_satisfaction_distribution'] = {str(k): int(v) for k,v in df.EnvironmentSatisfaction.value_counts().sort_index().items()}
    profile['performance_rating_distribution'] = {str(k): int(v) for k,v in df.PerformanceRating.value_counts().sort_index().items()}
    PROCESSED.mkdir(parents=True, exist_ok=True); EXPORTS.mkdir(parents=True, exist_ok=True)
    out = PROCESSED / 'employees_clean.csv'; df.to_csv(out, index=False)
    (PROCESSED / 'data_quality_report.json').write_text(json.dumps(profile, indent=2), encoding='utf-8')
    con = duckdb.connect(str(PROCESSED / 'talentiq.duckdb'))
    con.register('input_df', df); con.execute('CREATE OR REPLACE TABLE Fact_Employee AS SELECT * FROM input_df')
    con.execute('CREATE OR REPLACE TABLE Dim_Department AS SELECT DISTINCT Department FROM Fact_Employee')
    con.execute('CREATE OR REPLACE TABLE Dim_JobRole AS SELECT DISTINCT JobRole, Department FROM Fact_Employee')
    con.execute('CREATE OR REPLACE TABLE Dim_Education AS SELECT DISTINCT Education, EducationField FROM Fact_Employee')
    con.execute('CREATE OR REPLACE TABLE Dim_EmployeeAttributes AS SELECT DISTINCT EmployeeNumber, AgeGroup, SalaryBand, TenureGroup, Gender, MaritalStatus FROM Fact_Employee')
    con.close()
    with pd.ExcelWriter(EXPORTS / 'TalentIQ_HR_Analytics.xlsx', engine='openpyxl') as xw:
        df.to_excel(xw, sheet_name='Employees', index=False)
        pd.DataFrame([profile]).to_excel(xw, sheet_name='Quality Summary', index=False)
        pd.DataFrame({'field':df.columns, 'type':[str(x) for x in df.dtypes], 'description':[('Derived age segment' if c=='AgeGroup' else 'Derived monthly income band' if c=='SalaryBand' else 'Derived company tenure segment' if c=='TenureGroup' else 'Binary attrition indicator' if c=='AttritionFlag' else 'Source dataset field') for c in df.columns]}).to_excel(xw, sheet_name='Data Dictionary', index=False)
    return df, profile

if __name__ == '__main__':
    _, p = transform(); print(json.dumps(p, indent=2))
