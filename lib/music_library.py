from lib.track import *

class MusicLibrary:
    # Public properties:
    #   tracks: a list of instances of Track

    def __init__(self):
        self.tracks = list()

    def add(self, track):
        # track is an instance of Track
        # Track gets added to the library
        # Returns nothing
    
        self.tracks.append(track)

    def search(self, keyword):
        # keyword is a string
        # Returns a list of instances of track that match the keyword
        if type(keyword) is not str:
            raise TypeError("Keyword should be a string")
        elif not self.tracks:
            return list()
        
        return list(filter(lambda track: track.matches(keyword), self.tracks))
