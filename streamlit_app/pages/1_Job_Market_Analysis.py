import streamlit as st
import duckdb

st.set_page_config(
    page_title="Job Market Analysis",
    layout="wide")

st.title("Job Market Analysis")

st.write(
    "Explore employers and employment types in the Swedish Data Engineer job market.")


con = duckdb.connect("data/job_market.duckdb", read_only=True)

# Hämta de 10 främsta arbetsgivarna
top_employers = con.execute("""
    SELECT
        e.employer,
        COUNT(*) AS number_of_jobs
    FROM fact_job_ads f
    JOIN dim_employer e
        ON f.employer_id = e.employer_id
    GROUP BY e.employer
    ORDER BY number_of_jobs DESC
    LIMIT 10
""").df()

st.subheader("Top 10 Employers")
st.bar_chart(
    top_employers,
    x="employer",
    y="number_of_jobs"
)

# Hämta antalet jobbannonser per anställningsform
employment_types = con.execute("""
    SELECT
        t.employment_type,
        COUNT(*) AS number_of_jobs
    FROM fact_job_ads f
    JOIN dim_employment_type t
        ON f.employment_type_id = t.employment_type_id
    GROUP BY t.employment_type
    ORDER BY number_of_jobs DESC
""").df()

st.subheader("Employment Types")
st.bar_chart(
    employment_types,
    x="employment_type",
    y="number_of_jobs"
)