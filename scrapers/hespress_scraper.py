import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import os

url = "https://www.hespress.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

articles = []

for item in soup.find_all("h3")[:10]:

    title = item.get_text(strip=True)

    if title:

        articles.append({
            "title": title,
            "source": "Hespress",
            "date_scraped": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

df = pd.DataFrame(articles)

os.makedirs("data/bronze", exist_ok=True)

df.to_json(
    "data/bronze/hespress.json",
    orient="records",
    force_ascii=False,
    indent=4
)

print(df.head())