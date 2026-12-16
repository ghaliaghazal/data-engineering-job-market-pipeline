
import streamlit as st
import duckdb
import plotly.express as px

st.title("Skills Analysis")

st.write(
    "Explore the most required skills in the Swedish Data Engineer job market"
)

# Anslut till DuckDB
con = duckdb.connect("data/job_market.duckdb", read_only=True)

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
    orientation="h"
)

fig.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig, use_container_width=True)

# Hämta alla kompetenser
all_skills = con.execute("""
    SELECT
        skill,
        number_of_jobs
    FROM skill_counts
    ORDER BY number_of_jobs DESC
""").df()

st.subheader("Skills Distribution")

fig = px.treemap(
    all_skills,
    path=["skill"],
    values="number_of_jobs"
)

st.plotly_chart(fig, use_container_width=True)