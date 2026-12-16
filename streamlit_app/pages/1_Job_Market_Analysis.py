import streamlit as st
import duckdb

st.set_page_config(
    page_title="Job Market Analysis",
    layout="wide")

st.title("Job Market Analysis")

st.write(
    "Explore employers and employment types in the Swedish Data Engineer job market.")

# Connect to DuckDB
con = duckdb.connect("data/job_market.duckdb", read_only=True)
