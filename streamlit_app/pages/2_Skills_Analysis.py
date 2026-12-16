
import streamlit as st
import duckdb
import plotly.express as px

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