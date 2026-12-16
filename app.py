import streamlit as st
import duckdb

st.set_page_config(page_title="Data Engineer Job Market", layout="wide")

st.title("Swedish Data Engineer Job Market")
st.write("Analysis of Swedish Data Engineer job advertisements.")

# Anslut till DuckDB
con = duckdb.connect("data/job_market.duckdb", read_only=True)

# Visa totalt antal jobbannonser
total_jobs = con.execute(
    "SELECT COUNT(*) FROM fact_job_ads"
).fetchone()[0]

st.metric("Total Job Ads", total_jobs)

# Visa antal jobbannonser per år
jobs_by_year = con.execute("""
    SELECT
        d.year,
        COUNT(*) AS number_of_jobs
    FROM fact_job_ads f
    JOIN dim_date d
        ON f.date_id = d.date_id
    GROUP BY d.year
    ORDER BY d.year
""").df()

st.subheader("Job Ads by Year")
st.bar_chart(jobs_by_year, x="year", y="number_of_jobs")