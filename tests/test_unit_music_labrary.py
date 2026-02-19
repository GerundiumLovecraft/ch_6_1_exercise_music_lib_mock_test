from lib.music_library import *
from pytest import mark, raises, fixture
from unittest.mock import Mock

@mark.run(order = 2)
@mark.describe("MusicLibrary Unit test with mocks")
class TestUnitMusicLibrary:

    @fixture
    def test_mock_track(self):
        mock_track = Mock()
        mock_track.title = "Title"
        mock_track.artist = "Artist"
        mock_track.matches = Mock(side_effect = lambda keyword: keyword.lower() == mock_track.title.lower() or keyword.lower() == mock_track.artist.lower())

        return mock_track
    
    @fixture
    def test_mock_track_list(self):
        mock_track_one = Mock()
        mock_track_two = Mock()
        mock_track_three = Mock()
        mock_track_four = Mock()
        mock_track_five = Mock()

        mock_track_one.title = "Track"
        mock_track_one.artist = "Artist"
        mock_track_one.matches = Mock(side_effect = lambda keyword: keyword.lower() == mock_track_one.title.lower() or keyword.lower() == mock_track_one.artist.lower())

        mock_track_two.title = "Track"
        mock_track_two.artist = "Musician"
        mock_track_two.matches = Mock(side_effect = lambda keyword: keyword.lower() == mock_track_two.title.lower() or keyword.lower() == mock_track_two.artist.lower())

        mock_track_three.title = "Song"
        mock_track_three.artist = "Artist"
        mock_track_three.matches = Mock(side_effect = lambda keyword: keyword.lower() == mock_track_three.title.lower() or keyword.lower() == mock_track_three.artist.lower())

        mock_track_four.title = "Song"
        mock_track_four.artist = "Musician"
        mock_track_four.matches = Mock(side_effect = lambda keyword: keyword.lower() == mock_track_four.title.lower() or keyword.lower() == mock_track_four.artist.lower())

        mock_track_five.title = "Song"
        mock_track_five.artist = "Artist"
        mock_track_five.matches = Mock(side_effect = lambda keyword: keyword.lower() == mock_track_five.title.lower() or keyword.lower() == mock_track_five.artist.lower())

        return [mock_track_one, mock_track_two, mock_track_three, mock_track_four, mock_track_five]

    
    @fixture
    def test_music_library(self):
        return MusicLibrary()
    
    @mark.it("MusicLibrary initialises with an empty track list")
    def test_music_library_init_empty_track_list(self, test_music_library):
        assert test_music_library.tracks == []

    @mark.it("search() returns an empty list if the track list is empty")
    def test_search_returns_emmpty_list_when_track_list_empty(self, test_music_library):
        assert test_music_library.search("test") == list()

    @mark.it("add() appends a track to the list")
    def test_add_appends_track_to_list(self, test_music_library, test_mock_track):
        test_music_library.add(test_mock_track)

        assert type(test_music_library.tracks) is list
        assert len(test_music_library.tracks) == 1
        assert test_music_library.tracks == [test_mock_track]
    
    @mark.it("add() appends multiple consequent tracks to the list without errors")
    def test_add_multiple_tracks(self, test_music_library, test_mock_track_list):
        for mock_track in test_mock_track_list:
            test_music_library.add(mock_track)
        
        assert test_music_library.tracks == test_mock_track_list
    
    @mark.it("search() returns a list of tracks that match the keyword")
    def test_search_returns_list_of_matches(self, test_music_library, test_mock_track_list):
        for mock_track in test_mock_track_list:
            test_music_library.add(mock_track)
        
        # Search for 'Track'
        search_track = test_music_library.search("Track")
        assert search_track == [test_mock_track_list[0], test_mock_track_list[1]]
        # Search for 'Artist'
        search_artist = test_music_library.search("Artist")
        assert search_artist == [test_mock_track_list[0], test_mock_track_list[2], test_mock_track_list[4]]
        # Search for 'Song'
        search_song = test_music_library.search('song')
        assert search_song == test_mock_track_list[2:]
        # Search for 'Musician'
        search_musician = test_music_library.search('musician')
        assert search_musician == [test_mock_track_list[1], test_mock_track_list[3]]
    
    @mark.it("search() returns an empty list if not metches found")
    def test_search_returns_empty_list_no_match(self, test_music_library, test_mock_track_list):
        for mock_track in test_mock_track_list:
            test_music_library.add(mock_track)
        
        search_concert = test_music_library.search("Concert")

        assert type(search_concert) == list
        assert search_concert == []
    
    @mark.it("search() raises an error when non-string parameter is passed as keyword")
    def test_search_raise_error_invalid_param_type(self, test_music_library):
        error_msg = "Keyword should be a string"
        invalid_type_list = [1, 1.5, True, dict()]

        for invalid_type in invalid_type_list:
            with raises(TypeError) as type_err:
                test_music_library.search(invalid_type)
            
            type_err_msg = str(type_err.value)
            assert type_err_msg == error_msg