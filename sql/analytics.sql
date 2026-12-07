-- TalentIQ SQL analytics. All results describe a cross-sectional sample.

-- 1. Workforce KPIs: conditional aggregation.
SELECT COUNT(*) AS total_employees,
       SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS attrition_count,
       SUM(CASE WHEN Attrition='No' THEN 1 ELSE 0 END) AS retained_employees,
       ROUND(100.0*AVG(AttritionFlag),2) AS attrition_rate_pct,
       ROUND(100.0*(1-AVG(AttritionFlag)),2) AS retention_rate_pct,
       ROUND(AVG(MonthlyIncome),2) AS average_income,
       MEDIAN(MonthlyIncome) AS median_income,
       AVG(Age) AS average_age, AVG(YearsAtCompany) AS average_tenure,
       AVG(JobSatisfaction) AS average_job_satisfaction,
       AVG(EnvironmentSatisfaction) AS average_environment_satisfaction,
       AVG(YearsInCurrentRole) AS average_years_in_current_role
FROM Fact_Employee;

-- 2. Department workforce, attrition rate and ranking (window function).
WITH dept AS (
 SELECT Department, COUNT(*) AS employees, SUM(AttritionFlag) AS leavers,
        AVG(AttritionFlag) AS attrition_rate, AVG(MonthlyIncome) AS average_income
 FROM Fact_Employee GROUP BY Department
)
SELECT *, ROUND(100*attrition_rate,2) AS attrition_pct,
       RANK() OVER (ORDER BY attrition_rate DESC) AS attrition_rank
FROM dept ORDER BY attrition_rank;

-- 3. Role analysis with dimension joins and conditional aggregation.
SELECT d.Department,r.JobRole,COUNT(*) AS employees,
 SUM(CASE WHEN f.Attrition='Yes' THEN 1 ELSE 0 END) AS leavers,
 ROUND(100.0*AVG(f.AttritionFlag),2) AS attrition_pct,
 AVG(f.MonthlyIncome) AS average_income, MEDIAN(f.MonthlyIncome) AS median_income
FROM Fact_Employee f
JOIN Dim_Department d USING (Department)
JOIN Dim_JobRole r USING (JobRole,Department)
GROUP BY d.Department,r.JobRole ORDER BY attrition_pct DESC;

-- 4. Attrition segmentation by age group.
SELECT AgeGroup,COUNT(*) AS employees,SUM(AttritionFlag) AS leavers,
 ROUND(100.0*AVG(AttritionFlag),2) AS attrition_pct
FROM Fact_Employee GROUP BY AgeGroup ORDER BY MIN(Age);

-- 5. Attrition segmentation by salary band.
SELECT SalaryBand,COUNT(*) AS employees,SUM(AttritionFlag) AS leavers,
 ROUND(100.0*AVG(AttritionFlag),2) AS attrition_pct
FROM Fact_Employee GROUP BY SalaryBand ORDER BY MIN(MonthlyIncome);

-- 6. Attrition segmentation by overtime.
SELECT OverTime,COUNT(*) AS employees,SUM(AttritionFlag) AS leavers,
 ROUND(100.0*AVG(AttritionFlag),2) AS attrition_pct
FROM Fact_Employee GROUP BY OverTime ORDER BY OverTime;

-- 7. Satisfaction-based segmentation (job and environment satisfaction).
SELECT JobSatisfaction,EnvironmentSatisfaction,COUNT(*) AS employees,
 SUM(AttritionFlag) AS leavers,ROUND(100.0*AVG(AttritionFlag),2) AS attrition_pct
FROM Fact_Employee
GROUP BY JobSatisfaction,EnvironmentSatisfaction
ORDER BY JobSatisfaction,EnvironmentSatisfaction;

-- 8. Attrition by tenure segment.
SELECT TenureGroup,COUNT(*) AS employees,SUM(AttritionFlag) AS leavers,
 ROUND(100.0*AVG(AttritionFlag),2) AS attrition_pct
FROM Fact_Employee GROUP BY TenureGroup ORDER BY MIN(YearsAtCompany);

-- 9. Compensation distribution and comparison by attrition outcome.
SELECT Attrition,COUNT(*) AS employees,AVG(MonthlyIncome) AS average_income,
 MEDIAN(MonthlyIncome) AS median_income,MIN(MonthlyIncome) AS minimum_income,
 MAX(MonthlyIncome) AS maximum_income
FROM Fact_Employee GROUP BY Attrition ORDER BY Attrition;

-- 10. Monthly income by department and job role.
SELECT Department,JobRole,COUNT(*) AS employees,AVG(MonthlyIncome) AS average_income,
 MEDIAN(MonthlyIncome) AS median_income
FROM Fact_Employee GROUP BY Department,JobRole ORDER BY Department,average_income DESC;

-- 11. Career development and performance indicators.
SELECT JobLevel,PerformanceRating,COUNT(*) AS employees,
 AVG(YearsAtCompany) AS average_years_at_company,
 AVG(YearsInCurrentRole) AS average_years_in_current_role,
 AVG(YearsSinceLastPromotion) AS average_years_since_promotion,
 AVG(WorkLifeBalance) AS average_work_life_balance,
 ROUND(100.0*AVG(AttritionFlag),2) AS attrition_pct
FROM Fact_Employee GROUP BY JobLevel,PerformanceRating
ORDER BY JobLevel,PerformanceRating;
