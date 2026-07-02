import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.scrapethissite.com/pages/simple/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

data_countries = []

countries = soup.find_all("div", class_="country")

for country in countries:
    name = country.find("h3", class_="country-name").text.strip()
    capital = country.find("span", class_="country-capital").text.strip()
    population = country.find("span", class_="country-population").text.strip()
    area = country.find("span", class_="country-area").text.strip()
    
    data_countries.append([name, capital, population, area])

df = pd.DataFrame(data_countries, columns=["Nama Negara", "Ibukota", "Populasi", "Luas Wilayah"])

df.to_csv("data_negara.csv", index=False)

print("Scraping berhasil! Data telah disimpan ke 'data_negara.csv'.")
print(df.head()) 