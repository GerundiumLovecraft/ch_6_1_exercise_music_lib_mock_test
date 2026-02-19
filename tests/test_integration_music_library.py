from lib.music_library import *
from lib.track import *
from pytest import mark, fixture

@mark.run(order=3)
@mark.describe("MusicLibrary + Track Integration test")
class TestIntegrationMusicLibraryAndTrack:

    @fixture
    def test_music_library(self):
        return MusicLibrary()
    
    @fixture
    def test_track(self):
        return Track("Cool song", "Awesome musician")
    
    @fixture
    def test_track_list(self):
        track_one = Track("Title", "Artist")
        track_two = Track("Title", "Musician")
        track_three = Track("Song", "Artist")
        track_four = Track("Song", "Musician")
        track_five = Track("Song", "Artist")

        return [track_one, track_two, track_three, track_four, track_five]

    @mark.it("add() appends a track to the list")
    def test_add_appends_track_to_list(self, test_music_library, test_track):
        test_music_library.add(test_track)

        assert type(test_music_library.tracks) is list
        assert len(test_music_library.tracks) == 1
        assert test_music_library.tracks == [test_track]
    
    @mark.it("add() appends multiple consequent tracks to the list without errors")
    def test_add_multiple_tracks(self, test_music_library, test_track_list):
        for mock_track in test_track_list:
            test_music_library.add(mock_track)
        
        assert test_music_library.tracks == test_track_list
    
    @mark.it("search() returns a list of tracks that match the keyword")
    def test_search_returns_list_of_matches(self, test_music_library, test_track_list):
        for mock_track in test_track_list:
            test_music_library.add(mock_track)
        
        # Search for 'Title'
        search_track = test_music_library.search("Title")
        assert search_track == [test_track_list[0], test_track_list[1]]
        # Search for 'Artist'
        search_artist = test_music_library.search("Artist")
        assert search_artist == [test_track_list[0], test_track_list[2], test_track_list[4]]
        # Search for 'Song'
        search_song = test_music_library.search('song')
        assert search_song == test_track_list[2:]
        # Search for 'Musician'
        search_musician = test_music_library.search('musician')
        assert search_musician == [test_track_list[1], test_track_list[3]]
    
    @mark.it("search() returns an empty list if not metches found")
    def test_search_returns_empty_list_no_match(self, test_music_library, test_track_list):
        for mock_track in test_track_list:
            test_music_library.add(mock_track)
        
        search_concert = test_music_library.search("Concert")

        assert type(search_concert) == list
        assert search_concert == []