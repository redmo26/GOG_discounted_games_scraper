# GOG Discounted Games Scraper

A Python script that grabs discounted games from GOG (pages 1–3, USD), filters for deals under `$5.00`, sorts them cheapest-first, and saves them to `cheap_games.csv`.

## Setup & Run
Install `requests` (`pip install requests`), then run `python scraper.py` from the project folder.

## Output
Creates `cheap_games.csv` with three columns: `title`, `price`, and `discount`.
