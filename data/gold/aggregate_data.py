import pandas as pd

# Läs data från Silver
df = pd.read_csv(
    "data/silver/clean_job_ads.csv",
    parse_dates=["publication_date", "application_deadline"]
)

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
    freq="D"
)

dim_date = pd.DataFrame({"date": date_range})

# Skapa datum-ID och datumuppgifter
dim_date["date_id"] = dim_date["date"].dt.strftime("%Y%m%d").astype(int)
dim_date["year"] = dim_date["date"].dt.year
dim_date["month"] = dim_date["date"].dt.month
dim_date["quarter"] = dim_date["date"].dt.quarter
dim_date["day"] = dim_date["date"].dt.day

# Välj kolumnordning
dim_date = dim_date[
    ["date_id", "date", "year", "month", "quarter", "day"]
]

# Spara dimensionstabellen
dim_date.to_csv("data/gold/dim_date.csv", index=False)

print("Date dimension created:", len(dim_date))
print(dim_date.head())


# Skapa dimensionstabell för arbetsgivare
dim_employer = df[["employer"]].drop_duplicates().copy()

# Sortera arbetsgivare
dim_employer = dim_employer.sort_values("employer")

# Skapa arbetsgivar-ID
dim_employer["employer_id"] = range(1, len(dim_employer) + 1)

# Välj kolumnordning
dim_employer = dim_employer[
    ["employer_id", "employer"]
]

# Spara dimensionstabellen
dim_employer.to_csv("data/gold/dim_employer.csv", index=False)

print("Employer dimension created:", len(dim_employer))
print(dim_employer.head())


# Skapa dimensionstabell för anställningsform
dim_employment_type = df[["employment_type"]].drop_duplicates().copy()

dim_employment_type = dim_employment_type.sort_values("employment_type")

dim_employment_type["employment_type_id"] = range(
    1, len(dim_employment_type) + 1)

dim_employment_type = dim_employment_type[
    ["employment_type_id", "employment_type"]]

dim_employment_type.to_csv(
    "data/gold/dim_employment_type.csv", index=False)

print("Employment type dimension created:", len(dim_employment_type))
print(dim_employment_type.head())