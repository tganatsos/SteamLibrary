from .game import Game
from typing import List

class Library: 
    def __init__(self, games: List[Game]):
        self.games = games
    
    def sort_by_name(self):
        return sorted(self.games, key=lambda g: g.name.lower())
    
    def sort_by_playtime(self, descending=True):
        return sorted(self.games, key=lambda g: g.playtime, reverse=descending)
    
    def search(self, query):
        q = query.lower()
        return[g for g in self.games if q in g.name.lower()]
    
    def total_playtime_hours(self):
       return sum(g.playtime_hours for g in self.games)