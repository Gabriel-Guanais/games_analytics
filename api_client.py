import requests

URL = "https://www.freetogame.com/api/games"

def fetch_games():
    """fetches games from the FreeToGame API"""
    response = requests.get(URL)
    response.raise_for_status()
    return response.json()
 

