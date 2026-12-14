import pandas as pd
import ast
from collections import Counter


df = pd.read_csv("data/silver/clean_job_ads.csv")

# Läs kompetenser från must_have
skills = []

for value in df["must_have"]:
    data = ast.literal_eval(value)

    for skill in data["skills"]:
        skills.append(skill["label"])

print(skills[:20])

# Räkna hur många gånger varje kompetens förekommer
skill_counts = Counter(skills)

print(skill_counts.most_common(10))