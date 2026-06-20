import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Career Compass AI",
    page_icon="🎯",
    layout="wide",
)
st.title("Career Compass AI")
st.subheader("Student Employability Assessment System")
st.markdown("----")
st.write("""Analyze student employability, identify skill gaps,
    generate recommendations, and simulate future improvements. 
    """)


st.header("📋 Student Profile")

col1,col2=st.columns(2)

with col1:
    cgpa=st.slider(
        "CGPA",0.0,10.0,8.0,step=0.1
    )

    technical_skill_score=st.slider(
        "Technical Skill Score",0,100,75
    )

with col2:
    soft_skill_score=st.slider(
        "Soft Skill Score",0,100,75
    )

    backlogs=st.slider(
        "Number of Backlogs",0,5,0
    )

BENCHMARK_CGPA = 8.43
BENCHMARK_TECH = 78.91
BENCHMARK_SOFT = 77.26
BENCHMARK_BACKLOGS = 1.01

analyze=st.button("Analyze Profile")
if analyze:
    employability_score= (
        (cgpa * 10) * 0.30 +
        technical_skill_score * 0.35 +
        soft_skill_score * 0.25 +
        ((5 - backlogs) * 20) * 0.10
                          )
    employability_score = round(employability_score, 2)

    if employability_score >= 85:
        category = "Highly Employable"
    elif employability_score >= 70:
        category = "Moderately Employable"
    else:
        category = "Need Improvement"


    if backlogs >= 3:
        risk = "High Risk"
    elif backlogs >= 1:
        risk = "Medium Risk"
    else:
        risk = "Low Risk"

    st.markdown("---")

    col1,col2,col3=st.columns(3)

    with col1:
        st.metric(
            "Employability Score",
            employability_score
        )
    with col2:
        st.metric(
            "Category",
            category
        )
    with col3:
        st.metric(
            "Risk Level",
            risk
        )

    st.markdown("---")
    st.subheader("📊 Benchmark Comparison")

    comparison_df = pd.DataFrame({
        "Metric": [
            "CGPA",
            "Technical Skills",
            "Soft Skills",
            "Backlogs"
        ],
        "Your Score": [
            cgpa,
            technical_skill_score,
            soft_skill_score,
            backlogs
        ],
        "Benchmark": [
            BENCHMARK_CGPA,
            BENCHMARK_TECH,
            BENCHMARK_SOFT,
            BENCHMARK_BACKLOGS
        ]
    })

    st.bar_chart(comparison_df.set_index("Metric"))
    st.info(
        "This chart compares the student's profile with the average profile of placed students."
    )