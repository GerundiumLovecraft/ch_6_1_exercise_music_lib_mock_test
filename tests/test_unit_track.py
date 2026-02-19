from lib.track import *
from pytest import mark, raises

@mark.run(order = 1)
@mark.describe("Track class Unit test")
class TestUnitTrack:

    @mark.it("Track initialises without errors with title and artist provided")
    def test_track_init_with_parameters(self):
        title = "Title"
        artist = "Artist"
        new_track = Track(title, artist)

        assert new_track.title == title
        assert new_track.artist == artist
    
    @mark.it("On initialisation Track raises TypeError when incorrect type for title is passed")
    def test_track_init_with_incorrect_title_type(self):
        invalid_title_list = [1, 1.5, True, list(), set()]
        artist = "Artist"
        error_msg = "Title should be a string"

        for invalid_title in invalid_title_list:
            with raises(TypeError) as type_err:
                Track(invalid_title, artist)
            
            type_err_msg = str(type_err.value)
            assert type_err_msg == error_msg
        

    @mark.it("On initialisation Track raises TypeError when incorrect type for artist is passed")
    def test_track_init_with_incorrect_artist_type(self):
        title = "Title"
        invalid_artist_list = [1, 1.5, True, list(), set()]
        error_msg = "Artist should be a string"

        for invalid_artist in invalid_artist_list:
            with raises(TypeError) as type_err:
                Track(title, invalid_artist)
            
            type_err_msg = str(type_err.value)
            assert type_err_msg == error_msg
    
    @mark.it("matches() returns true if title matches")
    def test_matches_returns_true_title_match(self):
        title = "Title"
        artist = "Artist"
        new_track = Track(title, artist)

        assert new_track.matches("Title") is True

    @mark.it("matches() returns true if artist matches")
    def test_matches_returns_true_artist_match(self):
        title = "Title"
        artist = "Artist"
        new_track = Track(title, artist)

        assert new_track.matches("Artist") is True

    @mark.it("matches() is case insensitive")
    def test_matches_returns_true_title_match(self):
        title = "Title"
        artist = "Artist"
        new_track = Track(title, artist)

        assert new_track.matches("title") is True
    
    @mark.it("matches() returns false if no match")
    def test_matches_returns_false_no_match(self):
        title = "Title"
        artist = "Artist"
        new_track = Track(title, artist)

        assert new_track.matches("Tiiitle") is False

    @mark.it("matches() raises error if non-string type is entered as keyword")
    def test_matches_returns_true_title_match(self):
        title = "Title"
        artist = "Artist"
        new_track = Track(title, artist)
        error_msg = "Keyword should be a string"

        invalid_type_list = [1, 1.5, True, list()]

        for invalid_type in invalid_type_list:
            with raises(TypeError) as type_err:
                new_track.matches(invalid_type)
            
            type_err_msg = str(type_err.value)
            assert type_err_msg == error_msg