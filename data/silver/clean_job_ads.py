import pandas as pd

# Läs rådata från Bronze
df = pd.read_json("data/bronze/raw_job_ads.json")

# Välj viktiga kolumner
columns_to_keep = [
    "id",
    "headline",
    "employer",
    "description",
    "occupation",
    "occupation_group",
    "occupation_field",
    "must_have",
    "nice_to_have",
    "publication_date",
    "application_deadline",
    "employment_type",
    "working_hours_type"
]

# Skapa en rensad DataFrame
df_clean = df[columns_to_keep].copy()

# Konvertera datumkolumner till datetime
df_clean["publication_date"] = pd.to_datetime(df_clean["publication_date"])
df_clean["application_deadline"] = pd.to_datetime(df_clean["application_deadline"])


# Kontrollera resultatet
print("Number of job ads:", len(df_clean))
print("Number of columns:", len(df_clean.columns))
print(df_clean.columns.tolist())

# Spara den rensade datan i Silver
df_clean.to_csv("data/silver/clean_job_ads.csv", index=False)

print("Silver data saved successfully!")

# Läs den sparade Silver-filen
df_silver = pd.read_csv(
    "data/silver/clean_job_ads.csv",
    parse_dates=["publication_date", "application_deadline"]
)

# Kontrollera saknade värden
print(df_silver.isnull().sum().sort_values(ascending=False))

# Kontrollera dubbletter baserat på jobbannonsens ID
print("Number of duplicate IDs:", df_silver["id"].duplicated().sum())

# Kontrollera datatyper
print(df_silver.dtypes)

# Undersök efterfrågade kompetenser
print(df_silver["must_have"].head(5))
print(df_silver["nice_to_have"].head(5))

print(df_silver["must_have"].iloc[2])