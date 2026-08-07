import unittest
from unittest.mock import patch

from app import app


SAMPLE_MOVIE = {
    "Title": "Arrival",
    "Year": "2016",
    "Rated": "PG-13",
    "Runtime": "116 min",
    "Genre": "Drama, Mystery, Sci-Fi",
    "Director": "Denis Villeneuve",
    "Actors": "Amy Adams, Jeremy Renner, Forest Whitaker",
    "Plot": "A linguist works with the military to communicate with alien lifeforms.",
    "Language": "English",
    "Country": "United States, Canada",
    "Poster": "N/A",
    "imdbRating": "7.9",
    "Ratings": [{"Source": "Internet Movie Database", "Value": "7.9/10"}],
}


class MovieSearchRoutesTest(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def test_homepage_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Stories worth", response.data)

    def test_blank_search_shows_prompt(self):
        response = self.client.get("/search")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"What are you watching tonight?", response.data)

    @patch("app.fetch_movie", return_value=(SAMPLE_MOVIE, None))
    def test_search_displays_movie_details(self, fetch_movie):
        response = self.client.get("/search?movie=Arrival")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Denis Villeneuve", response.data)
        self.assertIn(b"7.9", response.data)
        fetch_movie.assert_called_once_with("Arrival")

    @patch("app.fetch_movie", return_value=(None, "Movie not found!"))
    def test_missing_movie_displays_helpful_error(self, _fetch_movie):
        response = self.client.get("/search?movie=Not+A+Real+Movie")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Check the spelling and try again", response.data)


if __name__ == "__main__":
    unittest.main()
