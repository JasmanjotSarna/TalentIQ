# Data dictionary

All 35 original columns are preserved from the public source: Age, Attrition, BusinessTravel, DailyRate, Department, DistanceFromHome, Education, EducationField, EmployeeCount, EmployeeNumber, EnvironmentSatisfaction, Gender, HourlyRate, JobInvolvement, JobLevel, JobRole, JobSatisfaction, MaritalStatus, MonthlyIncome, MonthlyRate, NumCompaniesWorked, Over18, OverTime, PercentSalaryHike, PerformanceRating, RelationshipSatisfaction, StandardHours, StockOptionLevel, TotalWorkingYears, TrainingTimesLastYear, WorkLifeBalance, YearsAtCompany, YearsInCurrentRole, YearsSinceLastPromotion, YearsWithCurrManager.

Derived fields: `AttritionFlag` (Yes=1); `AgeGroup` (Under 25, 25–34, 35–44, 45–54, 55+); `SalaryBand` (<3,000; 3,000–5,999; 6,000–9,999; 10,000–14,999; 15,000+); `TenureGroup` (0–1, 2–3, 4–5, 6–10, 10+ company years). Education and satisfaction scales retain source-coded integers.
