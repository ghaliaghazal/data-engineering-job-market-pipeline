import requests
import json

url = "https://historical.api.jobtechdev.se/search"

all_ads = []
limit = 100
offset = 0

while True:
    response = requests.get(
        url,
        params={
            "q": "Data Engineer",
            "limit": limit,
            "offset": offset,
            "published-after": "2025-01-01",
            "published-before": "2026-12-31",
            "sort": "pubdate-desc"
        }
    )

    print("Status:", response.status_code, "Offset:", offset)
    
    if response.status_code != 200:
        print(response.text)
        break 

    data = response.json()
    all_ads.extend(data["hits"])

    if not data["hits"] or len(all_ads) >= data["total"]["value"]:
        break

    offset += limit

with open("data/bronze/raw_job_ads.json", "w", encoding="utf-8") as file:
    json.dump(all_ads, file, ensure_ascii=False, indent=4)

print("Total ads:", data["total"]["value"])
print("Returned ads:", len(all_ads))

print(data.keys())
print(data["hits"][0].keys())