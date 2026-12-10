import pandas as pd

# Läs data från Silver
df = pd.read_csv(
    "data/silver/clean_job_ads.csv",
    parse_dates=["publication_date", "application_deadline"]
)

# Kontrollera datan
print("Number of job ads:", len(df))
print(df.head())