class Song:
    def __init__(self, id, title, artist, album, duration):
        self.id = id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration

    def display_song(self):
        print(f"ID: {self.id}")
        print(f"Title: {self.title}")
        print(f"Artist: {self.artist}")
        print(f"Album: {self.album}")
        print(f"Duration: {self.duration} seconds")

