import requests
import pandas as pd
import time

url = "https://www.scrapethissite.com/pages/ajax-javascript/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

years = [2015, 2014, 2013, 2012, 2011, 2010]
all_films = []

print("Mengambil data film dari API AJAX...")

for year in years:
    print(f"Scraping data tahun {year}...")
    
    params = {
        "ajax": "true",
        "year": year
    }
    
    response = requests.get(url, headers=headers, params=params)
    
    if response.status_code == 200:
        data_json = response.json()
        
        for film in data_json:
            title = film.get("title", "").strip()
            nominations = film.get("nominations", 0)
            awards = film.get("awards", 0)
            
            best_picture = "Yes" if film.get("best_picture") else "No"
            
            all_films.append([title, year, nominations, awards, best_picture])
            
    time.sleep(2)

kolom_tabel = ["Title", "Year", "Nominations", "Awards", "Best Picture"]
df = pd.DataFrame(all_films, columns=kolom_tabel)

df.to_csv("oscar_winning_films.csv", index=False)

print("\nScraping AJAX berhasil! Data telah disimpan ke 'oscar_winning_films.csv'.")
print(df.head(10)) 