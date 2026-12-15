import streamlit as st
import duckdb

st.set_page_config(page_title="Data Engineer Job Market", layout="wide")

st.title("Swedish Data Engineer Job Market")
st.write("Analysis of Swedish Data Engineer job advertisements.")

# Anslut till DuckDB
con = duckdb.connect("data/job_market.duckdb", read_only=True)

# Visa tabellerna
st.subheader("Database Tables")
tables = con.execute("SHOW TABLES").df()
st.dataframe(tables)