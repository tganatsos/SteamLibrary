from .steam_api_client import get_owned_games
from .factories import create_game_object
from .storage import save_raw_games
from .library import Library

if __name__ == "__main__":
    data = get_owned_games()
    raw_games = data["response"]["games"]
    save_raw_games(raw_games)
    games = [create_game_object(g) for g in raw_games]
    lib = Library(games)

    print(f"You have {len(lib.games)} games. ")
    print(f"Total playtime: {lib.total_playtime_hours():.1f} hours")

    print("\nFirst 10 alphabetically: ")

    for game in lib.sort_by_name()[:10]:
        print(f"- {game.name} ({game.playtime_hours:.1f} h)")