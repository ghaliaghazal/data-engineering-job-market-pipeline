import duckdb

# Öppna databasen
con = duckdb.connect("data/job_market.duckdb")

# Hämta jobbannonser med datum, arbetsgivare och anställningsform
result = con.execute("""
    SELECT
        fact_job_ads.id,
        fact_job_ads.headline,
        dim_date.date,
        dim_employer.employer,
        dim_employment_type.employment_type
    FROM fact_job_ads
    JOIN dim_date
        ON fact_job_ads.date_id = dim_date.date_id
    JOIN dim_employer
        ON fact_job_ads.employer_id = dim_employer.employer_id
    JOIN dim_employment_type
        ON fact_job_ads.employment_type_id = dim_employment_type.employment_type_id
    LIMIT 10
""").fetchdf()

print(result)


# Visa arbetsgivare med flest jobbannonser
result = con.execute("""
    SELECT
        dim_employer.employer,
        COUNT(*) AS number_of_jobs
    FROM fact_job_ads
    JOIN dim_employer
        ON fact_job_ads.employer_id = dim_employer.employer_id
    GROUP BY dim_employer.employer
    ORDER BY number_of_jobs DESC
    LIMIT 10
""").fetchdf()

print(result)

con.close()