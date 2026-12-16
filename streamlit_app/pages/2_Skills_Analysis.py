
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

# Visa alla kompetenser i en tabell
all_skills = con.execute("""
    SELECT
        skill,
        number_of_jobs
    FROM skill_counts
    ORDER BY number_of_jobs DESC
""").df()

st.subheader("All Required Skills")

st.dataframe(
    all_skills,
    use_container_width=True,
    hide_index=True,
    column_config={
        "skill": "Skill",
        "number_of_jobs": "Number of Jobs"
    }
)