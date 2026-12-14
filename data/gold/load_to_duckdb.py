
import duckdb

# Skapa eller öppna databasen
con = duckdb.connect("data/job_market.duckdb")

# Läs in Gold-tabellerna
con.execute("""
    CREATE OR REPLACE TABLE dim_date AS
    SELECT * FROM read_csv_auto('data/gold/dim_date.csv')
""")

con.execute("""
    CREATE OR REPLACE TABLE dim_employer AS
    SELECT * FROM read_csv_auto('data/gold/dim_employer.csv')
""")

con.execute("""
    CREATE OR REPLACE TABLE dim_employment_type AS
    SELECT * FROM read_csv_auto('data/gold/dim_employment_type.csv')
""")

con.execute("""
    CREATE OR REPLACE TABLE fact_job_ads AS
    SELECT * FROM read_csv_auto('data/gold/fact_job_ads.csv')
""")

print("Gold tables loaded into DuckDB!")

con.close()
