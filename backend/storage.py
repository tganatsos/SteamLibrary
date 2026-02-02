from .game import Game
import os
import json
from .factories import create_game_object

FOLDER = "data/"
PATH = os.path.join(FOLDER, "library.json")
RawGame = dict[str, object]

def save_raw_games(raw_games: list[RawGame]) -> None:

    if not os.path.exists(FOLDER):
        os.makedirs(FOLDER)

    with open(PATH, 'w', encoding='utf-8') as file: 
        json.dump(raw_games, file, indent=2) 





def load_raw_games() -> list[RawGame]: 
    if os.path.isfile(PATH) and os.access(PATH, os.R_OK):
        with open(PATH, 'r', encoding='utf-8') as data:
            data_json = json.load(data)
        return data_json
    else: 
        print("File missing")
        raise FileNotFoundError("Library file not found, please sync first. ")
    



def load_games() -> list[Game]: 
    raw_games_list = load_raw_games()
    games = []
    for raw in raw_games_list:
       games.append(create_game_object(raw))
    return games