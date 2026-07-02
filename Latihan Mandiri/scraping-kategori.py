import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://quotes.toscrape.com"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

data = []

tags = soup.find_all('a', class_='tag')

for tag in tags:
    data.append([tag.text, tag.get('href')])

df = pd.DataFrame(data, columns=["Kategori","Link"])

df.to_csv('kategori.csv', index=False)

print(df)