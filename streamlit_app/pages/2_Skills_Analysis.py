
import streamlit as st
import duckdb
import plotly.express as px
import plotly.graph_objects as go
from styles import apply_styles, style_chart, show_table

apply_styles()

st.title("Skills Analysis")

st.write(
    "Explore the most required skills in the Swedish Data Engineer job market"
)

# Anslut till DuckDB
con = duckdb.connect("data/job_market.duckdb", read_only=True)

# Hämta statistik om kompetenser
total_skill_mentions = con.execute("""
    SELECT SUM(number_of_jobs)
    FROM skill_counts
""").fetchone()[0]

ads_with_skills = con.execute("""
    SELECT COUNT(*)
    FROM fact_job_ads
    WHERE must_have NOT LIKE '%''skills'': []%'
""").fetchone()[0]

different_skills = con.execute("""
    SELECT COUNT(*)
    FROM skill_counts
""").fetchone()[0]

st.subheader("Skills Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Skill Mentions", total_skill_mentions)
col2.metric("Job Advertisements with Skills", ads_with_skills)
col3.metric("Unique Skills", different_skills)

# Hämta de mest efterfrågade kompetenserna
skills = con.execute("""
    SELECT
        skill,
        number_of_jobs
    FROM skill_counts
    ORDER BY number_of_jobs DESC
    LIMIT 10
""").df()

st.subheader(" Most Required Skills")

fig = px.bar(
    skills,
    x="number_of_jobs",
    y="skill",
    orientation="h",
    labels={
        "number_of_jobs": "Number of Jobs",
        "skill": ""
    }
)

fig.update_layout(
    yaxis={
        "categoryorder": "total ascending",
        "tickfont": {"color": "#ffffff"}
    },
    xaxis={
        "tickfont": {"color": "#ffffff"},
        "title_font": {"color": "#ffffff"}
    }
)
fig = style_chart(fig)

st.plotly_chart(fig, use_container_width=True)

# Visa alla kompetenser i en tabell
all_skills = con.execute("""
    SELECT
        skill,
        number_of_jobs
    FROM skill_counts
    ORDER BY number_of_jobs DESC
""").df()

st.subheader("All Required Skills")

fig = go.Figure(data=[
    go.Table(
        header=dict(
            values=["Skill", "Number of Jobs"],
            fill_color="#473345",
            font=dict(color="#ffffff", size=14),
            align="left"
        ),
        cells=dict(
            values=[
                all_skills["skill"],
                all_skills["number_of_jobs"]
            ],
            fill_color="#3C405B",
            font=dict(color="#ffffff", size=13),
            align="left",
            height=30
        )
    )
])

fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=0, r=0, t=10, b=10)
)

st.plotly_chart(fig, use_container_width=True)