import pandas as pd
import ast


df = pd.read_csv("data/silver/clean_job_ads.csv")

# Läs kompetenser från must_have
skills = []

for value in df["must_have"]:
    data = ast.literal_eval(value)

    for skill in data["skills"]:
        skills.append(skill["label"])

print(skills[:20])