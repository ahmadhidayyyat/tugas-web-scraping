import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

url = "https://www.scrapethissite.com/pages/forms/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

print("Mengambil data dari website...")
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

data_hockey = []

teams = soup.find_all("tr", class_="team")

for team in teams:
    name = team.find("td", class_="name").text.strip()
    year = team.find("td", class_="year").text.strip()
    wins = team.find("td", class_="wins").text.strip()
    losses = team.find("td", class_="losses").text.strip()
    
    ot_losses = team.find("td", class_="ot-losses").text.strip() 
    
    win_pct = team.find("td", class_="pct").text.strip()
    gf = team.find("td", class_="gf").text.strip()
    ga = team.find("td", class_="ga").text.strip()
    diff = team.find("td", class_="diff").text.strip()
    
    data_hockey.append([name, year, wins, losses, ot_losses, win_pct, gf, ga, diff])

kolom_tabel = ["Team Name", "Year", "Wins", "Losses", "OT Losses", "Win %", "Goals For", "Goals Against", "Diff"]

df = pd.DataFrame(data_hockey, columns=kolom_tabel)

df.to_csv("hockey_teams.csv", index=False)

print("\nScraping berhasil! Data telah disimpan ke 'hockey_teams.csv'.")
print(df.head()) 