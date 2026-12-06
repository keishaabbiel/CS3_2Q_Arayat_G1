#Magtoto, Ceryna Eulyss P.
class Song:
    def __init__(self, title, album, artist, duration, language):
        self.title = title
        self.album = album
        self.artist = artist
        self.duration = duration
        self.language = language
    
    def __str__(self):
        return(f"Title: {self.title}\nAlbum: {self.album} \nArtist: {self.artist}\nDuration: {self.duration} seconds\nLanguage: {self.language}")

mysong = Song("Geyser", "Be The Cowboy", "Mitski", 144, "English")
print(mysong)
