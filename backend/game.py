class Game: 
    def __init__(self, appid, name, playtime_minutes, last_played=None, image_url=None):
        self.appid = appid
        self.name = name
        self.playtime = playtime_minutes
        self.last_played = last_played
        self.image_url = image_url

    @property
    def playtime_hours(self):
        return self.playtime /60