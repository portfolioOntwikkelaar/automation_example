import requests
import csv

url = "https://jsonplaceholder.typicode.com/posts"

responce = requests.get(url, timeout=10)
responce.raise_for_status()

data = responce.json()

with open("posts.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)

print("API data opgeslagen in posts.csv")