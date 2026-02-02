from .storage import load_games, save_raw_games
from .library import Library 
from .steam_api_client import get_owned_games



if __name__ == "__main__":
    try:
        games = load_games()
    except FileNotFoundError as e: 
        print(e)
        answer = input("No local library found. Fetch games from Steam? [Y/N]: ").strip().lower()
        if answer.startswith("y"):
            data = get_owned_games()
            raw_games = data["response"]["games"]

            save_raw_games(raw_games)

            games = load_games()
            lib = Library(games)
            print(f"Initial sync complete. You now have {len(lib.games)} games.")
        else: 
            print("Exiting without syncing. ")
            raise SystemExit
    else:
        lib = Library(games)

    def print_game_list(games): 
        if not games: 
            print("No games to display.") 
            return
        for game in games: 
            print(f" - {game.name} ({game.playtime_hours:.1f} h)")

    print("Please select an option")
    while True: 
        selection = input("\n 1 - List all games \n 2 - Show top 10 by playtime \n 3 - Search by name \n 4 - Refresh data \n 5 - Quit \n")
        match selection.strip(): 
            case "1":
                games_sorted = lib.sort_by_name()
                print_game_list(games_sorted)
            case "2": 
                games_sorted = lib.sort_by_playtime()[:10]
                print_game_list(games_sorted)

            case "3": 
                query = input("Enter search text: ")
                matches = lib.search(query.strip())
                print_game_list(matches)
            case "4": 
                data = get_owned_games()
                raw_games = data["response"]["games"]
                save_raw_games(raw_games)
                games = load_games()
                lib = Library(games)
                print(f"Library refreshed. You now have {len(lib.games)} games.")
            case "5": 
                print("Goodbye") 
                break
            case _: 
                print("Invalid selection, please try again.")
        