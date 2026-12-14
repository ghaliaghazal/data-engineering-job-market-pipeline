import pandas as pd
import ast

# Förenkla kompetens och utbildningsinformation
def simplify_requirements(value):
    if isinstance(value, str):
        data = ast.literal_eval(value)
    else:
        data = value

    categories = [
        "skills",
        "languages",
        "work_experiences",
        "education",
        "education_level"]

    simplified = {}

    for category in categories:
        simplified[category] = [
            {
                "concept_id": item.get("concept_id"),
                "label": item.get("label")
            }
            for item in data[category]]

    return str(simplified)

# Förenkla information om anställningsform
def simplify_employment_type(value):
    if isinstance(value, str):
        data = ast.literal_eval(value)
    else:
        data = value

    return str({
        "concept_id": data.get("concept_id"),
        "label": data.get("label")})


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
    "working_hours_type"]

# Skapa en rensad DataFrame
df_clean = df[columns_to_keep].copy()

# Förenkla informationen
df_clean["must_have"] = df_clean["must_have"].apply(simplify_requirements)
df_clean["nice_to_have"] = df_clean["nice_to_have"].apply(simplify_requirements)
df_clean["employment_type"] = df_clean["employment_type"].apply(simplify_employment_type)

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
    parse_dates=["publication_date", "application_deadline"])

# Kontrollera saknade värden
print(df_silver.isnull().sum().sort_values(ascending=False))

# Kontrollera dubbletter baserat på jobbannonsens ID
print("Number of duplicate IDs:", df_silver["id"].duplicated().sum())

# Kontrollera datatyper
print(df_silver.dtypes)

# Undersök efterfrågade kompetenser
print(df_silver["must_have"].head(5))
print(df_silver["nice_to_have"].head(5))
print(df_silver["employment_type"].head(5))

print(df_silver["must_have"].iloc[2])


