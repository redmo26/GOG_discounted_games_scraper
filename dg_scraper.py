import requests
import csv

rows=[]
for page in range(1, 4):
    url = f"https://catalog.gog.com/v1/catalog?limit=48&order=desc%3Atrending&discounted=eq%3Atrue&productType=in%3Agame%2Cpack%2Cdlc%2Cextras&page={page}&countryCode=DZ&locale=en-US&currencyCode=USD"
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    r.encoding = "utf-8"
    data = r.json()
    games = data["products"]  
    for game in games:
        rows.append({
            "title": game["title"],
            "price": game["price"]["final"],
            "discount": game["price"].get("discount")
            })     

print("number of games is: ",len(rows))

cheap_games=[]
for row in rows:
    clean_price = float(row["price"].replace("$","").strip())
    if clean_price < 5.00:
        cheap_games.append({
            "title": row["title"],
            "price": clean_price,
            "discount": row["discount"]
            })
        
cheap_games.sort(key=lambda game: game["price"])   

with open("cheap_games.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "price","discount"])   
    writer.writeheader() 
    writer.writerows(cheap_games)   

print("Saved", len(cheap_games), "games to cheap_games.csv")




