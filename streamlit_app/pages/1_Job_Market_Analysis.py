import streamlit as st
import duckdb
import plotly.express as px
from styles import apply_styles, style_chart

apply_styles()

st.set_page_config(
    page_title="Job Market Analysis",
    layout="wide")

st.title("Job Market Analysis")

st.write(
    "Explore employers and employment types in the Swedish Data Engineer job market.")


con = duckdb.connect("data/job_market.duckdb", read_only=True)

# Hämta tillgängliga anställningsformer
employment_options = con.execute("""
    SELECT DISTINCT employment_type
    FROM dim_employment_type
    WHERE employment_type IS NOT NULL
    ORDER BY employment_type
""").df()["employment_type"].tolist()

selected_employment = st.selectbox(
    "Employment Type",
    ["All"] + employment_options
)

employment_filter = (
    "" if selected_employment == "All"
    else f"AND t.employment_type = '{selected_employment}'"
)

# Visa statistik över arbetsgivare
total_employers = con.execute(f"""
    SELECT COUNT(DISTINCT f.employer_id)
    FROM fact_job_ads f
    JOIN dim_employment_type t
        ON f.employment_type_id = t.employment_type_id
    WHERE 1=1
        {employment_filter}
""").fetchone()[0]

average_jobs = con.execute(f"""
    SELECT AVG(number_of_jobs)
    FROM (
        SELECT
            f.employer_id,
            COUNT(*) AS number_of_jobs
        FROM fact_job_ads f
        JOIN dim_employment_type t
            ON f.employment_type_id = t.employment_type_id
        WHERE 1=1
            {employment_filter}
        GROUP BY f.employer_id
    )
""").fetchone()[0] or 0

st.subheader("Employer Overview")

col1, col2 = st.columns(2)

col1.metric("Total Employers", total_employers)
col2.metric("Average Job Advertisement per Employer", round(average_jobs, 1))

# Hämta de 10 främsta arbetsgivarna
top_employers = con.execute(f"""
    SELECT
        e.employer,
        COUNT(*) AS number_of_jobs
    FROM fact_job_ads f
    JOIN dim_employer e
        ON f.employer_id = e.employer_id
    JOIN dim_employment_type t
        ON f.employment_type_id = t.employment_type_id
    WHERE 1=1
        {employment_filter}
    GROUP BY e.employer
    ORDER BY number_of_jobs DESC
    LIMIT 10
""").df()

st.subheader("Top 10 Employers")

fig = px.bar(
    top_employers,
    x="number_of_jobs",
    y="employer",
    orientation="h",
    labels={
        "number_of_jobs": "Number of Jobs",
        "employer": ""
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

fig = px.pie(
    employment_types,
    names="employment_type",
    values="number_of_jobs",
    hole=0.5
)

fig.update_traces(
    textinfo="percent",
    textposition="inside"
)

st.plotly_chart(fig, use_container_width=True)

