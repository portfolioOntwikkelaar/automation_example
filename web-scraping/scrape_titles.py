import requests
from bs4 import BeautifulSoup
import csv

url = "https://portfolioontwikkelaar.github.io/teslaDesign"

responce = requests.get(url, timeout=10)
responce.raise_for_status()

soup = BeautifulSoup(responce.text, "html.parser")

titles = [h1.text.strip() for h1 in soup.find_all("h1")]

with open("titles.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["title"])
    for t in titles:
        writer.writerow([t])

print("Klaar. Titles opgeslagen")