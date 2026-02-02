import os
import requests
from dotenv import load_dotenv

load_dotenv()

STEAM_API_KEY = os.getenv("STEAM_API_KEY")
STEAM_ID = os.getenv("STEAM_ID")
BASE_URL = "https://api.steampowered.com"

def get_owned_games() -> dict:
    url = f"{BASE_URL}/IPlayerService/GetOwnedGames/v0001/"

    params = {
        "key": STEAM_API_KEY,
        "steamid": STEAM_ID,
        "include_appinfo": True,
        "include_played_free_games": True,
        "format": "json"
    }
    
    response = requests.get(url, params=params)
    response.raise_for_status()

    raw_game = response.json()
    return raw_game
