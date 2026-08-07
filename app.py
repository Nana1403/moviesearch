"""Flask application for searching and exploring movies with the OMDb API."""

import os

import requests
from dotenv import load_dotenv
from flask import Flask, render_template, request


load_dotenv()

app = Flask(__name__)

OMDB_URL = "https://www.omdbapi.com/"
# Keep the old spelling as a temporary fallback for existing local .env files.
API_KEY = os.getenv("MOVIE_API_KEY") or os.getenv("MOVIE-API-KEY")
EXPLORE_KEYWORDS = ("Batman", "Marvel", "Action", "Harry Potter", "Animation")


def omdb_request(**params):
    """Return an OMDb response, or a user-friendly error message."""
    if not API_KEY:
        return None, "MovieSearch is not configured yet. Add MOVIE_API_KEY to your .env file."

    try:
        response = requests.get(
            OMDB_URL,
            params={**params, "apikey": API_KEY},
            timeout=8,
        )
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        return None, "The movie service is unavailable right now. Please try again shortly."

    if data.get("Response") == "False":
        return None, data.get("Error", "No movie was found.")

    return data, None


def fetch_movie(title):
    """Fetch one movie by its exact title."""
    return omdb_request(t=title, plot="short")


def fetch_explore_movies():
    """Build a varied, deduplicated set of movies for the explore page."""
    movies = []
    seen_ids = set()
    last_error = None

    for keyword in EXPLORE_KEYWORDS:
        data, error = omdb_request(s=keyword, type="movie")
        if error:
            last_error = error
            continue

        for movie in data.get("Search", []):
            movie_id = movie.get("imdbID")
            if movie_id and movie_id not in seen_ids:
                seen_ids.add(movie_id)
                movies.append(movie)
            if len(movies) == 15:
                return movies, None

    return movies, last_error if not movies else None


@app.get("/")
def homepage():
    return render_template("homepage.html")


@app.get("/explore")
def explore_page():
    movies, error = fetch_explore_movies()
    return render_template("explorepage.html", movies=movies, error=error)


@app.route("/search", methods=["GET", "POST"])
def movie_search():
    title = (request.values.get("movie") or "").strip()
    movie = None
    error = None

    if title:
        movie, error = fetch_movie(title)
        if error == "Movie not found!":
            error = f'No movie named "{title}" was found. Check the spelling and try again.'

    return render_template(
        "search_page.html",
        movie=movie,
        error=error,
        query=title,
    )


if __name__ == "__main__":
    app.run(debug=True)
