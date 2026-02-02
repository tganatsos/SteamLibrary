from .game import Game
from typing import Any

RawGame = dict[str, Any]

def create_game_object(raw_game: RawGame) -> Game: 
   appid = raw_game.get("appid")
   name = raw_game.get("name", "Unknown")
   playtime = raw_game.get("playtime_forever", 0 )
   last_played = raw_game.get('rtime_last_played', None)

   image_url = f"https://cdn.akamai.steamstatic.com/steam/apps/{appid}/header.jpg"

   return Game(appid, name, playtime, last_played, image_url)