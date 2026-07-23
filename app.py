# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt
# import numpy as np
#
#
# st.set_page_config(
#     page_title="Career Compass AI",
#     page_icon="🎯",
#     layout="wide",
# )
# st.title("Career Compass AI")
# st.subheader("Student Employability Assessment System")
# st.markdown("----")
# st.write("""Analyze student employability, identify skill gaps,
#     generate recommendations, and simulate future improvements.
#     """)
#
# st.header("📋 Student Profile")
#
# col1,col2=st.columns(2)
#
# with col1:
#     cgpa=st.slider(
#         "CGPA",0.0,10.0,8.0,step=0.1
#     )
#
#     technical_skill_score=st.slider(
#         "Technical Skill Score",0,100,75
#     )
#
# with col2:
#     soft_skill_score=st.slider(
#         "Soft Skill Score",0,100,75
#     )
#
#     backlogs=st.slider(
#         "Number of Backlogs",0,5,0
#     )
#
# BENCHMARK_CGPA = 8.43
# BENCHMARK_TECH = 78.91
# BENCHMARK_SOFT = 77.26
# BENCHMARK_BACKLOGS = 1.01
#
# if "analyzed" not in st.session_state:
#     st.session_state.analyzed=False
#
# if st.button("Analyze Profile"):
#     st.session_state.analyzed=True
#
# if st.session_state.analyzed:
#
#     cgpa_score=(cgpa/10)*100
#
#     employability_score= (
#         cgpa_score * 0.30 +
#         technical_skill_score * 0.35 +
#         soft_skill_score * 0.25 +
#         ((5 - backlogs) * 20) * 0.10
#                           )
#     employability_score = round(employability_score, 2)
#
#     if employability_score >= 85:
#         category = "Highly Employable"
#     elif employability_score >= 70:
#         category = "Moderately Employable"
#     else:
#         category = "Need Improvement"
#
#
#     if backlogs >= 3:
#         risk = "High Risk"
#     elif backlogs >= 1:
#         risk = "Medium Risk"
#     else:
#         risk = "Low Risk"
#
#     st.markdown("---")
#
#     col1,col2,col3=st.columns(3)
#
#     with col1:
#         st.metric(
#             "Employability Score",
#             employability_score
#         )
#     with col2:
#         st.metric(
#             "Category",
#             category
#         )
#     with col3:
#         st.metric(
#             "Risk Level",
#             risk
#         )
#
#
#
#     st.markdown("---")
#     st.subheader("📊 Benchmark Comparison")
#
#     comparison_df = pd.DataFrame({
#         "Metric": [
#             "CGPA",
#             "Technical Skills",
#             "Soft Skills",
#             "Backlogs"
#         ],
#         "Your Score": [
#             cgpa,
#             technical_skill_score,
#             soft_skill_score,
#             backlogs
#         ],
#         "Benchmark": [
#             BENCHMARK_CGPA,
#             BENCHMARK_TECH,
#             BENCHMARK_SOFT,
#             BENCHMARK_BACKLOGS
#         ]
#     })
#
#     st.bar_chart(comparison_df.set_index("Metric"))
#     st.info(
#         "This chart compares the student's profile with the average profile of placed students."
#     )
#
#
#     st.markdown("---")
#     st.subheader("📈 Skill Profile Radar Chart")
#
#     labels = [
#         "CGPA",
#         "Technical Skills",
#         "Soft Skills",
#         "Backlog Score"
#     ]
#
#     values = [
#         cgpa * 10,
#         technical_skill_score,
#         soft_skill_score,
#         (5 - backlogs) * 20,
#     ]
#
#     angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
#
#     values += values[:1]
#     angles += angles[:1]
#
#     fig, ax = plt.subplots(
#         figsize=(6, 6),
#         subplot_kw=dict(polar=True)
#     )
#
#     ax.plot(angles, values)
#     ax.fill(angles, values, alpha=0.25)
#
#     ax.set_xticks(angles[:-1])
#     ax.set_xticklabels(labels)
#
#     st.pyplot(fig)
#
#     placement_probability = min(
#         round(employability_score * 1.05, 1),
#         100
#     )
#
#
#     st.markdown("---")
#     st.subheader("🎯 Placement Probability")
#
#     st.metric(
#         "Estimated Placement Probability",
#         f"{placement_probability}%"
#     )
#
#
#     st.markdown("---")
#     st.subheader("🔍Skill Gap Analysis")
#
#     gaps=[]
#     if cgpa<BENCHMARK_CGPA:
#         gaps.append("CGPA")
#     elif technical_skill_score<BENCHMARK_TECH:
#         gaps.append("Technical Skills")
#     elif soft_skill_score<BENCHMARK_SOFT:
#         gaps.append("Soft Skills")
#     elif backlogs>BENCHMARK_BACKLOGS:
#         gaps.append("Backlogs")
#
#     if gaps:
#         st.warning(f"Areas needing improvement : {",".join(gaps)}")
#     else:
#         st.success("You are above benchmark in all key areas!")
#
#
#     st.markdown("---")
#     st.subheader("💡Recommendations")
#
#     recommendations=[]
#
#     if technical_skill_score<BENCHMARK_TECH:
#         recommendations.append("Improve coding skills through DSA and projects.")
#
#     if soft_skill_score<BENCHMARK_SOFT:
#         recommendations.append("Work on communication and presentation skills.")
#
#     if cgpa<BENCHMARK_CGPA:
#         recommendations.append("Focus on academics to improve CGPA.")
#
#     if backlogs>0:
#         recommendations.append("Clear backlogs as early as possible.")
#
#
#     if recommendations:
#         for rec in recommendations:
#             st.write("✅",rec)
#     else:
#         st.success("Excellent profile! Keep maintaining your performance.")
#
#
#     st.markdown("---")
#     st.subheader("🚀Future Improvement Simulator ")
#
#     future_tech=st.slider("Future Technical Skill Score",
#                           0,100,technical_skill_score)
#     future_soft=st.slider("Future Soft Skill Score",
#                           0,100,soft_skill_score)
#
#     future_score = (
#             cgpa_score * 0.30 +
#             future_tech * 0.35 +
#             future_soft * 0.25 +
#             ((5 - backlogs) * 20) * 0.10
#     )
#
#     st.metric(
#         "Predicted Future Employability Score",
#         round(future_score, 2)
#     )
#
#
#     report = f"""
#     CAREER COMPASS AI REPORT
#     ========================
#
#     EMPLOYABILITY ASSESSMENT
#     ------------------------
#
#     Employability Score: {employability_score}
#     Category: {category}
#     Risk Level: {risk}
#     Placement Probability: {placement_probability}%
#
#     STUDENT PROFILE
#     ---------------
#     Technical Skill Score: {technical_skill_score}
#     Soft Skill Score: {soft_skill_score}
#     CGPA: {cgpa}
#     Backlogs: {backlogs}
#
#     RECOMMENDATIONS
#     ---------------
#     {recommendations}
#
#     FUTURE IMPROVEMENT
#     ------------------
#     Predicted Future Employability Score: {round(future_score, 2)}
#
#     """
#
#     st.download_button(
#         label="📥 Download Report",
#         data=report,
#         file_name="career_report.txt",
#         mime="text/plain"
#     )
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


st.set_page_config(
    page_title="Career Compass AI",
    page_icon="🎯",
    layout="wide",
)

st.title("Career Compass AI")
st.subheader("Student Employability Assessment System")
st.markdown("----")

st.write(
    """
    Analyze student employability, identify skill gaps,
    generate recommendations, and simulate future improvements.
    """
)

st.header("📋 Student Profile")

col1, col2 = st.columns(2)

with col1:
    cgpa = st.slider(
        "CGPA",
        0.0,
        10.0,
        8.0,
        step=0.1
    )

    technical_skill_score = st.slider(
        "Technical Skill Score",
        0,
        100,
        75
    )

with col2:
    soft_skill_score = st.slider(
        "Soft Skill Score",
        0,
        100,
        75
    )

    backlogs = st.slider(
        "Number of Backlogs",
        0,
        5,
        0
    )


BENCHMARK_CGPA = 8.43
BENCHMARK_TECH = 78.91
BENCHMARK_SOFT = 77.26
BENCHMARK_BACKLOGS = 1.01


if "analyzed" not in st.session_state:
    st.session_state.analyzed = False

if st.button("Analyze Profile"):
    st.session_state.analyzed = True


if st.session_state.analyzed:

    cgpa_score = (cgpa / 10) * 100

    employability_score = (
        cgpa_score * 0.30
        + technical_skill_score * 0.35
        + soft_skill_score * 0.25
        + ((5 - backlogs) * 20) * 0.10
    )

    employability_score = round(
        employability_score,
        2
    )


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

    col1, col2, col3 = st.columns(3)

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

    comparison_df = pd.DataFrame(
        {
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
        }
    )

    st.bar_chart(
        comparison_df.set_index("Metric")
    )

    st.info(
        "This chart compares the student's profile "
        "with the average profile of placed students."
    )


    st.markdown("---")
    st.subheader("📈 Skill Profile Radar Chart")

    labels = [
        "CGPA",
        "Technical Skills",
        "Soft Skills",
        "Backlog Score"
    ]

    values = [
        cgpa * 10,
        technical_skill_score,
        soft_skill_score,
        (5 - backlogs) * 20
    ]

    angles = np.linspace(
        0,
        2 * np.pi,
        len(labels),
        endpoint=False
    ).tolist()

    values += values[:1]
    angles += angles[:1]

    fig, ax = plt.subplots(
        figsize=(6, 6),
        subplot_kw=dict(polar=True)
    )

    ax.plot(
        angles,
        values
    )

    ax.fill(
        angles,
        values,
        alpha=0.25
    )

    ax.set_xticks(
        angles[:-1]
    )

    ax.set_xticklabels(
        labels
    )

    st.pyplot(fig)


    placement_probability = min(
        round(employability_score * 1.05, 1),
        100
    )


    st.markdown("---")
    st.subheader("🎯 Placement Probability")

    st.metric(
        "Estimated Placement Probability",
        f"{placement_probability}%"
    )


    st.markdown("---")
    st.subheader("🔍 Skill Gap Analysis")

    gaps = []

    if cgpa < BENCHMARK_CGPA:
        gaps.append("CGPA")

    elif technical_skill_score < BENCHMARK_TECH:
        gaps.append("Technical Skills")

    elif soft_skill_score < BENCHMARK_SOFT:
        gaps.append("Soft Skills")

    elif backlogs > BENCHMARK_BACKLOGS:
        gaps.append("Backlogs")


    if gaps:
        st.warning(
            f"Areas needing improvement: {', '.join(gaps)}"
        )

    else:
        st.success(
            "You are above benchmark in all key areas!"
        )


    st.markdown("---")
    st.subheader("💡 Recommendations")

    recommendations = []

    if technical_skill_score < BENCHMARK_TECH:
        recommendations.append(
            "Improve coding skills through DSA and projects."
        )

    if soft_skill_score < BENCHMARK_SOFT:
        recommendations.append(
            "Work on communication and presentation skills."
        )

    if cgpa < BENCHMARK_CGPA:
        recommendations.append(
            "Focus on academics to improve CGPA."
        )

    if backlogs > 0:
        recommendations.append(
            "Clear backlogs as early as possible."
        )


    if recommendations:
        for rec in recommendations:
            st.write(
                "✅",
                rec
            )

    else:
        st.success(
            "Excellent profile! Keep maintaining your performance."
        )


    st.markdown("---")
    st.subheader("🚀 Future Improvement Simulator")

    future_tech = st.slider(
        "Future Technical Skill Score",
        0,
        100,
        technical_skill_score
    )

    future_soft = st.slider(
        "Future Soft Skill Score",
        0,
        100,
        soft_skill_score
    )


    future_score = (
        cgpa_score * 0.30
        + future_tech * 0.35
        + future_soft * 0.25
        + ((5 - backlogs) * 20) * 0.10
    )


    st.metric(
        "Predicted Future Employability Score",
        round(future_score, 2)
    )


    # Convert the recommendations list into separate readable lines
    if recommendations:
        recommendation_text = "\n".join(
            f"- {rec}" for rec in recommendations
        )

    else:
        recommendation_text = (
            "No major recommendations. "
            "Keep maintaining your current performance."
        )


    report = f"""
CAREER COMPASS AI REPORT
========================

EMPLOYABILITY ASSESSMENT
------------------------
Employability Score: {employability_score}
Category: {category}
Risk Level: {risk}
Placement Probability: {placement_probability}%

STUDENT PROFILE
---------------
Technical Skill Score: {technical_skill_score}
Soft Skill Score: {soft_skill_score}
CGPA: {cgpa}
Backlogs: {backlogs}

RECOMMENDATIONS
---------------
{recommendation_text}

"""


    st.download_button(
        label="📥 Download Report",
        data=report,
        file_name="career_report.txt",
        mime="text/plain"
    )