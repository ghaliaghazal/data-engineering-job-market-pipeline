import pandas as pd
import ast

# Läs data från Silver
df = pd.read_csv(
    "data/silver/clean_job_ads.csv",
    parse_dates=["publication_date", "application_deadline"])
print(df["employment_type"].iloc[0])

# Kontrollera datan
print("Number of job ads:", len(df))
print(df.head())

# Undersök kompetenserna i jobbannonserna
print(df["must_have"].head(10))

# Skapa dimensionstabell för datum
dates = pd.concat([
    df["publication_date"],
    df["application_deadline"]
]).dropna().dt.normalize()

# Skapa alla datum mellan första och sista datumet
date_range = pd.date_range(
    start=dates.min(),
    end=dates.max(),
    freq="D")

dim_date = pd.DataFrame({"date": date_range})

# Skapa datum-ID och datumuppgifter
dim_date["date_id"] = dim_date["date"].dt.strftime("%Y%m%d").astype(int)
dim_date["year"] = dim_date["date"].dt.year
dim_date["month"] = dim_date["date"].dt.month
dim_date["quarter"] = dim_date["date"].dt.quarter
dim_date["day"] = dim_date["date"].dt.day

# Välj kolumnordning
dim_date = dim_date[
    ["date_id", "date", "year", "month", "quarter", "day"]]

# Spara dimensionstabellen
dim_date.to_csv("data/gold/dim_date.csv", index=False)

print("Date dimension created:", len(dim_date))
print(dim_date.head())


# Skapa dimensionstabell för arbetsgivare
dim_employer = df[["employer"]].copy()

# Konvertera text till dictionary och hämta företagsnamnet
dim_employer["employer"] = dim_employer["employer"].apply(
    lambda x: ast.literal_eval(x)["name"])

dim_employer = dim_employer.drop_duplicates()

# Sortera arbetsgivare
dim_employer = dim_employer.sort_values("employer")

# Skapa arbetsgivar-ID
dim_employer["employer_id"] = range(1, len(dim_employer) + 1)

dim_employer = dim_employer[
    ["employer_id", "employer"]]

dim_employer.to_csv("data/gold/dim_employer.csv", index=False)

print("Employer dimension created:", len(dim_employer))
print(dim_employer.head())

# Skapa dimensionstabell för anställningsform
dim_employment_type = df[["employment_type"]].copy()

# Hämta namnet på anställningsformen
dim_employment_type["employment_type"] = dim_employment_type["employment_type"].apply(
    lambda x: ast.literal_eval(x)["label"])

dim_employment_type = dim_employment_type.drop_duplicates()

# Sortera anställningsformer
dim_employment_type = dim_employment_type.sort_values("employment_type")

# Skapa ID för anställningsform
dim_employment_type["employment_type_id"] = range(
    1, len(dim_employment_type) + 1)

dim_employment_type = dim_employment_type[
    ["employment_type_id", "employment_type"]]

dim_employment_type.to_csv(
    "data/gold/dim_employment_type.csv", index=False)

print("Employment type dimension created:", len(dim_employment_type))
print(dim_employment_type.head())


# Skapa faktatabell för jobbannonser
fact_job_ads = df.copy()

# Hämta företagsnamnet i faktatabellen
fact_job_ads["employer"] = fact_job_ads["employer"].apply(
    lambda x: ast.literal_eval(x)["name"])

# Hämta namnet på anställningsformen i faktatabellen
fact_job_ads["employment_type"] = fact_job_ads["employment_type"].apply(
    lambda x: ast.literal_eval(x)["label"])

# Lägg till datum-ID från dim_date
fact_job_ads["date_id"] = (
    fact_job_ads["publication_date"]
    .dt.strftime("%Y%m%d")
    .astype(int))

# Lägg till arbetsgivar-ID från dim_employer
fact_job_ads = fact_job_ads.merge(
    dim_employer,
    on="employer",
    how="left")

# Lägg till anställningsforms-ID från dim_employment_type
fact_job_ads = fact_job_ads.merge(
    dim_employment_type,
    on="employment_type",
    how="left")

# Kontrollera ID i faktatabellen
print(fact_job_ads[["employer_id", "employment_type_id"]].head())

fact_job_ads = fact_job_ads[
    [
        "id",
        "date_id",
        "employer_id",
        "employment_type_id",
        "headline",
        "description",
        "occupation",
        "must_have",
        "nice_to_have",
        "publication_date",
        "application_deadline",
        "working_hours_type"
    ]
]

fact_job_ads.to_csv("data/gold/fact_job_ads.csv", index=False)

print("Fact table created:", len(fact_job_ads))
print(fact_job_ads.head())