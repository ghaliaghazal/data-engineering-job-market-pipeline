import json

with open("data/raw_job_ads.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print("Number of job ads:", len(data))
print(data[0]["headline"])