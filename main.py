import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://quotes.toscrape.com"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

data = []

quotes = soup.find_all("div", class_='quote')

for q in quotes:
    quote = q.find("span", class_="text").text
    author = q.find("small", class_="author").text
    data.append([quote, author])

df = pd.DataFrame(data, columns=["Quotes","Penulis"], )

df.to_csv('quotes.csv', index=False)

print(df)

