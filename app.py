import streamlit as st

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

analyze=st.button("Analyze Profile")