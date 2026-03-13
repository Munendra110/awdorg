import requests
from bs4 import BeautifulSoup
import json

URL = "https://your-live-website.com/projects"

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

data = []

cards = soup.find_all("div", class_="card")

for card in cards:
    title = card.find("h6").text.strip()
    location = card.find("p").text.strip()
    img = card.find("img")["src"]

    data.append({
        "title": title,
        "location": location,
        "img": img
    })

# JSON file create
with open("projects.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print("✅ Data scraped successfully")
