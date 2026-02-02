from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List

from .storage import load_games, save_raw_games
from .library import Library
from .game import Game
from .steam_api_client import get_owned_games


app = FastAPI()
origins = ["http://localhost:5173","http://127.0.0.1:5173"]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"],)

def build_summary_from_library(lib: Library) -> dict:
    game_count = len(lib.games)
    total_hours = lib.total_playtime_hours()
    return {"game_count": game_count, "total_hours": total_hours}

def game_to_dict(game: Game) -> dict: 
    return {
        "appid": game.appid,
        "name": game.name,
        "playtime_minutes": game.playtime,
        "playtime_hours": game.playtime_hours,
        "last_played": game.last_played,
        "image_url": game.image_url,
    }

@app.get("/games")
async def get_games():
    try: games = load_games()
    except FileNotFoundError: raise HTTPException(status_code=404, detail="Library file not found. Please refresh from Steam first.")
    
    lib = Library(games)
    
    return [game_to_dict(g) for g in lib.games]

@app.get("/summary")
async def get_summary():
    try: games = load_games()
    except FileNotFoundError: raise HTTPException(status_code=404, detail="Library file not found. Please refresh from Steam first.")
    lib = Library(games)

    return build_summary_from_library(lib)

@app.post("/refresh")
async def post_refresh():
    data = get_owned_games()
    raw_games = data["response"]["games"]
    save_raw_games(raw_games)
    games = load_games()
    lib = Library(games)
    return build_summary_from_library(lib)
    
