import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

data = []

for i in range(1, 3):
    url = f"https://quotes.toscrape.com/page/{i}"

    time.sleep(2)

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_='quote')

    for q in quotes:
        quote = q.find("span", class_="text").text
        author = q.find("small", class_="author").text
        data.append([quote, author])

df = pd.DataFrame(data, columns=["Quotes","Penulis"], )

df.to_excel('scraping-3-halaman.xlsx', index=False)

print(df)

