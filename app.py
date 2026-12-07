from pathlib import Path
import sys
import pandas as pd
import plotly.express as px
import streamlit as st
sys.path.insert(0, str(Path(__file__).parent))
from src.etl import transform, PROCESSED, RAW
from src.kpi import calculate

st.set_page_config(page_title='TalentIQ | Workforce Intelligence', page_icon='◈', layout='wide', initial_sidebar_state='expanded')
NAVY='#10263F'; TEAL='#2D8C89'; ORANGE='#E68A4A'; MUTED='#6A7C8D'
px.defaults.template='plotly_white'; px.defaults.color_discrete_sequence=[TEAL,NAVY,ORANGE,'#6C9FB0','#99B7A5']
st.markdown(f'''<style>
html,body,[class*="css"]{{font-family:Arial,sans-serif}} .stApp{{background:#F4F7FA}} [data-testid="stSidebar"]{{background:{NAVY}}} [data-testid="stSidebar"] *{{color:#F6FAFD}} .brand{{font:800 25px Arial,sans-serif;color:#fff;padding:10px 0 2px}} .tag{{color:#91B7BC;font-size:11px;letter-spacing:2px;text-transform:uppercase}} .hero{{background:linear-gradient(110deg,{NAVY},#1D4960);border-radius:18px;padding:24px 28px;color:white;margin:4px 0 18px}} .hero h1{{font:800 26px Arial,sans-serif;margin:0 0 5px}} .hero p{{color:#C6D9E2;margin:0}} div[data-testid="stMetric"]{{background:white;padding:17px 18px;border-radius:14px;border:1px solid #E7EDF2;box-shadow:0 3px 14px #10263f0a}} div[data-testid="stMetricLabel"]{{color:{MUTED}}} div[data-testid="stMetricValue"]{{color:{NAVY};font-family:Arial,sans-serif;font-weight:800}} .block-container{{padding-top:1.7rem;max-width:1500px}} .note{{background:#FFF7EF;border-left:3px solid {ORANGE};padding:10px 14px;color:#66564B;border-radius:6px;font-size:13px}}
</style>''', unsafe_allow_html=True)

if not (PROCESSED/'employees_clean.csv').exists():
    if RAW.exists(): transform()
    else: st.error('Run python -m src.etl after placing the source CSV in data/raw.'); st.stop()
df=pd.read_csv(PROCESSED/'employees_clean.csv')
st.sidebar.markdown('<div class="brand">◈ TalentIQ</div><div class="tag">Workforce intelligence</div>',unsafe_allow_html=True)
pages=['Workforce Overview','Attrition Intelligence','Compensation & Performance','Retention & Career Development','HR Analytics Explorer']
page=st.sidebar.radio('NAVIGATION',pages,label_visibility='visible')
st.sidebar.markdown('---')
st.sidebar.caption('FILTERS · update every view')
def options(col): return sorted(df[col].dropna().astype(str).unique())
filter_columns=[('filter_department','Department'),('filter_job_role','JobRole'),('filter_education','Education'),('filter_age_group','AgeGroup'),('filter_salary_band','SalaryBand'),('filter_overtime','OverTime'),('filter_attrition','Attrition'),('filter_tenure','TenureGroup')]
for key,column in filter_columns:
    if key not in st.session_state: st.session_state[key]=options(column)
dept=st.sidebar.multiselect('Department',options('Department'),key='filter_department')
roles=st.sidebar.multiselect('Job role',options('JobRole'),key='filter_job_role')
edu=st.sidebar.multiselect('Education',options('Education'),key='filter_education')
ages=st.sidebar.multiselect('Age group',options('AgeGroup'),key='filter_age_group')
sals=st.sidebar.multiselect('Salary band',options('SalaryBand'),key='filter_salary_band')
ot=st.sidebar.multiselect('Overtime',options('OverTime'),key='filter_overtime')
attr=st.sidebar.multiselect('Attrition status',options('Attrition'),key='filter_attrition')
ten=st.sidebar.multiselect('Tenure group',options('TenureGroup'),key='filter_tenure')
f=df[df.Department.isin(dept)&df.JobRole.isin(roles)&df.Education.astype(str).isin(edu)&df.AgeGroup.isin(ages)&df.SalaryBand.isin(sals)&df.OverTime.isin(ot)&df.Attrition.isin(attr)&df.TenureGroup.isin(ten)]
st.sidebar.caption(f'{len(f):,} of {len(df):,} employees in view')
def reset_filters():
    for key, column in filter_columns:
        st.session_state[key]=options(column)
if st.sidebar.button('Reset all filters',width='stretch',on_click=reset_filters): pass
def heading(title,desc): st.markdown(f'<div class="hero"><h1>{title}</h1><p>{desc}</p></div>',unsafe_allow_html=True)
def chart(fig): fig.update_layout(template='plotly_white',font_family='Arial, sans-serif',font_color=NAVY,margin=dict(l=12,r=12,t=42,b=12),paper_bgcolor='white',plot_bgcolor='white',colorway=[TEAL,NAVY,ORANGE,'#6C9FB0','#99B7A5']); st.plotly_chart(fig,width='stretch')
def kpis(data,secondary=False):
    x=calculate(data); items=[('Total Employees',f"{x['total_employees']:,}"),('Attrition Count',f"{x['attrition_count']:,}"),('Attrition Rate',f"{x['attrition_rate']:.1%}"),('Average Monthly Income',f"{x['average_monthly_income']:,.0f}")] if not secondary else [('Retained Employees',f"{x['retained_employees']:,}"),('Average Age',f"{x['average_age']:.1f} yrs"),('Average Tenure',f"{x['average_tenure']:.1f} yrs"),('Overtime',f"{x['overtime_rate']:.1%}")]
    cols=st.columns(4)
    for c,(label,val) in zip(cols,items): c.metric(label,val)
if page=='Workforce Overview':
    heading('Workforce Overview','A clear view of workforce composition, retention and compensation.')
    kpis(f); st.write(''); kpis(f,True); st.write('')
    a,b=st.columns([1.1,1]);
    with a: chart(px.bar(f.groupby('Department',as_index=False).size().sort_values('size',ascending=True),x='size',y='Department',orientation='h',title='Workforce by department',labels={'size':'Employees'}))
    with b: chart(px.bar(f.groupby('JobRole',as_index=False).size().sort_values('size',ascending=True),x='size',y='JobRole',orientation='h',title='Workforce by job role',labels={'size':'Employees'}))
    a,b=st.columns(2)
    with a: chart(px.histogram(f,x='Age',color='Attrition',nbins=18,barmode='overlay',opacity=.8,title='Age distribution'))
    with b: chart(px.histogram(f,x='Education',color='Attrition',barmode='group',title='Education distribution'))
    split=f.Attrition.value_counts().rename_axis('Status').reset_index(name='Employees')
    chart(px.pie(split,names='Status',values='Employees',hole=.58,title='Attrition versus retention',color='Status',color_discrete_map={'No':TEAL,'Yes':ORANGE}))
elif page=='Attrition Intelligence':
    heading('Attrition Intelligence','Compare observed attrition across workforce segments. Segment differences are descriptive and do not establish cause.')
    dims=[('Department','Attrition by department'),('JobRole','Attrition by job role'),('AgeGroup','Attrition by age group'),('SalaryBand','Attrition by salary band'),('OverTime','Attrition by overtime'),('JobSatisfaction','Attrition by job satisfaction'),('EnvironmentSatisfaction','Attrition by environment satisfaction'),('TenureGroup','Attrition by tenure group')]
    for i in range(0,len(dims),2):
        a,b=st.columns(2)
        for col,(dim,title) in zip((a,b),dims[i:i+2]):
            t=f.groupby(dim,as_index=False).agg(employees=('AttritionFlag','size'),attrition_rate=('AttritionFlag','mean')).sort_values('attrition_rate',ascending=True)
            with col: chart(px.bar(t,x='attrition_rate',y=dim,orientation='h',color='attrition_rate',color_continuous_scale=['#A9C9C7',ORANGE],title=title,labels={'attrition_rate':'Attrition rate','employees':'Employees'},hover_data=['employees']).update_layout(coloraxis_showscale=False))
elif page=='Compensation & Performance':
    heading('Compensation & Performance','Explore monthly income, job level, performance ratings and overtime patterns.')
    kpis(f)
    a,b=st.columns(2)
    with a: chart(px.histogram(f,x='MonthlyIncome',color='Attrition',nbins=30,barmode='overlay',opacity=.75,title='Monthly income distribution',labels={'MonthlyIncome':'Income (undocumented units)'}))
    with b: chart(px.box(f,x='Department',y='MonthlyIncome',color='Department',title='Income by department',labels={'MonthlyIncome':'Income (undocumented units)'}))
    a,b=st.columns(2)
    with a: chart(px.bar(f.groupby('JobRole',as_index=False).MonthlyIncome.mean().sort_values('MonthlyIncome'),x='MonthlyIncome',y='JobRole',orientation='h',title='Average income by role',labels={'MonthlyIncome':'Average income (undocumented units)'}))
    with b: chart(px.box(f,x='JobLevel',y='MonthlyIncome',title='Income by job level',labels={'MonthlyIncome':'Income (undocumented units)'}))
    a,b=st.columns(2)
    with a: chart(px.histogram(f,x='PerformanceRating',color='Attrition',barmode='group',title='Performance ratings'))
    with b: chart(px.histogram(f,x='OverTime',color='Attrition',barmode='group',title='Overtime segmentation'))
elif page=='Retention & Career Development':
    heading('Retention & Career Development','Current tenure and career indicators from a single cross-sectional sample.')
    a,b=st.columns(2)
    with a: chart(px.histogram(f,x='YearsAtCompany',color='Attrition',nbins=20,barmode='overlay',opacity=.8,title='Tenure distribution',labels={'YearsAtCompany':'Years at company'}))
    with b: chart(px.histogram(f,x='YearsInCurrentRole',color='Attrition',barmode='group',title='Years in current role'))
    a,b=st.columns(2)
    with a: chart(px.histogram(f,x='YearsSinceLastPromotion',color='Attrition',barmode='group',title='Years since last promotion'))
    with b: chart(px.histogram(f,x='JobSatisfaction',color='Attrition',barmode='group',title='Job satisfaction'))
    a,b=st.columns(2)
    with a: chart(px.histogram(f,x='WorkLifeBalance',color='Attrition',barmode='group',title='Work-life balance'))
    with b: chart(px.bar(f.groupby('TenureGroup',as_index=False).AttritionFlag.mean(),x='TenureGroup',y='AttritionFlag',title='Attrition rate by tenure group',labels={'AttritionFlag':'Attrition rate'}))
    st.markdown('<div class="note">No historical dates are present. Charts describe this sample and do not represent hiring, termination or headcount trends over time.</div>',unsafe_allow_html=True)
else:
    heading('HR Analytics Explorer','Segment the employee sample, inspect records, and download filtered results.')
    kpis(f)
    left,right=st.columns([1,2])
    with left:
        seg=st.selectbox('Segment employees by',['Department','JobRole','AgeGroup','SalaryBand','TenureGroup','EducationField','OverTime'])
        st.dataframe(f.groupby(seg,as_index=False).agg(employees=('EmployeeNumber','count'),attrition_count=('AttritionFlag','sum'),attrition_rate=('AttritionFlag','mean'),avg_income=('MonthlyIncome','mean')).sort_values('employees',ascending=False),hide_index=True,width='stretch')
        st.download_button('Download segment summary',f.groupby(seg,as_index=False).agg(employees=('EmployeeNumber','count'),attrition_count=('AttritionFlag','sum'),attrition_rate=('AttritionFlag','mean')).to_csv(index=False),'segment_summary.csv','text/csv',width='stretch')
    with right:
        st.subheader('Filtered employee records'); st.dataframe(f,width='stretch',height=380)
        st.download_button('Download filtered employee CSV',f.to_csv(index=False),'talentiq_filtered_employees.csv','text/csv')
    with st.expander('KPI definitions and SQL analytics'):
        st.markdown('**Attrition rate** = attrition cases ÷ employees in the current filter context. **Retention rate** = non-attrition cases ÷ employees. **Overtime rate** = employees reporting overtime ÷ filtered employees. Income values are shown in source units; currency is unspecified.')
        st.code(Path('sql/analytics.sql').read_text(encoding='utf-8'),language='sql')
        st.download_button('Download SQL analysis',Path('sql/analytics.sql').read_bytes(),'analytics.sql','text/sql')
if f.empty: st.info('No employees match these filters. Adjust one or more filters in the sidebar.')
st.caption(f'TalentIQ · Fictional IBM sample dataset · {len(f):,} records in this view · Descriptive analytics')
