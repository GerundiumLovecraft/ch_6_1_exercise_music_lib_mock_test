# File: lib/track.py

class Track:
    def __init__(self, title, artist):
        # title and artist are both strings
        if type(title) is not str:
            raise TypeError("Title should be a string")
        elif type(artist) is not str:
            raise TypeError("Artist should be a string")
        
        self.artist = artist
        self.title = title

    def matches(self, keyword):
        # keyword is a string
        # Returns true if the keyword matches either the title or artist
        if type(keyword) is not str:
            raise TypeError("Keyword should be a string")
        
        return keyword.lower() == self.title.lower() or keyword.lower() == self.artist.lower()
