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