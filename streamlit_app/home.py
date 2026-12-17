import streamlit as st
import duckdb
import plotly.express as px
from pathlib import Path
from styles import apply_styles, style_chart


apply_styles()

# Visa bild för Data Engineer-arbetsmarknaden i Sverige
image_path = Path(__file__).parent / "static" / "Data Engineering Job Market in Sweden.png"
st.image(str(image_path), use_container_width=True)

st.title("Swedish Data Engineer Job Market")

st.markdown("""
    Explore the Swedish Data Engineer job market through
    job advertisements, employer trends and demanded skills.
    """)

# Anslut till DuckDB
con = duckdb.connect("data/job_market.duckdb", read_only=True)

# Visa totalt antal jobbannonser
total_jobs = con.execute(
    "SELECT COUNT(*) FROM fact_job_ads").fetchone()[0]

# Visa nyckelstatistik
col1, col2, col3 = st.columns(3)

col1.metric("Total Job Advertisements", total_jobs)

total_employers = con.execute(
    "SELECT COUNT(*) FROM dim_employer").fetchone()[0]

col2.metric("Total Employers", total_employers)

total_employment_types = con.execute(
    "SELECT COUNT(*) FROM dim_employment_type").fetchone()[0]

col3.metric("Employment Types", total_employment_types)

# Visa datumintervallet
date_range = con.execute("""
    SELECT
        MIN(publication_date) AS first_date,
        MAX(publication_date) AS last_date
    FROM fact_job_ads
""").fetchone()

st.caption(
    f"Data period: {date_range[0].strftime('%Y-%m-%d')} "
    f"to {date_range[1].strftime('%Y-%m-%d')} "
    "| December 2026 contains incomplete data.")
    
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

st.subheader("Job Advertisements by Year")
###
fig = px.bar(
    jobs_by_year,
    x="year",
    y="number_of_jobs",
    labels={
        "year": "Year",
        "number_of_jobs": "Number of Jobs"
    }
)

fig.update_layout(
    xaxis={
        "tickfont": {"color": "#ffffff"},
        "title_font": {"color": "#ffffff"}
    },
    yaxis={
        "tickfont": {"color": "#ffffff"},
        "title_font": {"color": "#ffffff"}
    }
)

fig = style_chart(fig)

st.plotly_chart(fig, use_container_width=True)


#Visa antal jobbannonser per månad
jobs_by_month = con.execute("""
    SELECT
        d.year,
        d.month,
        COUNT(*) AS number_of_jobs
    FROM fact_job_ads f
    JOIN dim_date d
        ON f.date_id = d.date_id
    GROUP BY d.year, d.month
    ORDER BY d.year, d.month
""").df()

jobs_by_month["year"] = jobs_by_month["year"].astype(str)

st.subheader("Job Advertisements by Month")
fig = px.line(
    jobs_by_month,
    x="month",
    y="number_of_jobs",
    color="year",
    markers=True,
    labels={
        "month": "Month",
        "number_of_jobs": "Number of Jobs",
        "year": "Year"
    }
)

fig.update_layout(
    xaxis={
        "tickfont": {"color": "#ffffff"},
        "title_font": {"color": "#ffffff"}
    },
    yaxis={
        "tickfont": {"color": "#ffffff"},
        "title_font": {"color": "#ffffff"}
    },
    legend={
        "font": {"color": "#ffffff"}
    }
)

fig = style_chart(fig)

st.plotly_chart(fig, use_container_width=True)