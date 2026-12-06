# Keisha Abbiel B. Ramos
class Playlist:
  def __init__(self):
    self.songs = []
    
  def add (self, song):
    self.songs.append(songs)
    
  def getBy(self, title):
    target = title.strip().lover()
    for song in self.songs:
        if song.title.strip().lower() == target:
          return song
    return None
    
  def getAll(self):
    return self.songs
    
  def removeBy(self, title):
    song = self.getBy(title)
    if songs is not None:
      self.song.remove(song)
      return True
    return False
    
  def count(self):
    return len(self.songs)
