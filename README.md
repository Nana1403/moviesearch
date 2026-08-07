# 🎬 MovieSearch

MovieSearch is a simple web application that helps users search for movies and view useful information about them. Users can enter a movie title and quickly see details such as the poster, release year, genre, rating, plot, director, and cast.

## ✨ Features

- Search for a movie by title
- View the poster, release year, age rating, runtime, and genres
- See the director, cast, language, and country
- Compare ratings returned by OMDb, including the IMDb rating
- Read a short plot summary
- Browse a curated, deduplicated selection of movies
- See helpful messages for missing movies, configuration problems, and API errors
- Use a responsive cinema-inspired interface on desktop or mobile

## Demo Walkthrough

<img src="static/images/demo.gif" width=500>


## 🛠️ Tech Stack

- Python - for application logic and movie data
- Flask - for routes, forms, and HTML rendering
- Jinja - for dynamic templates
- HTML, CSS, and JavaScript - for the responsive interface
- OMDb API - for movie posters and information
- python-dotenv- for local environment variables
- Requests - for API calls

## ⚙️ How It Works

1. A user enters a movie title in a search form.
2. Flask receives the title through the `/search` route.
3. The app sends a safely encoded, time-limited request to the OMDb API.
4. OMDb returns the movie data, which Flask passes to a Jinja template.
5. MovieSearch displays the result in a responsive movie card or shows a helpful error.


## Local Setup

### 1. Open or clone the project

```bash
cd python-projects/regularprojects/moviesearch
```
Or clone it from GitHub:

```bash
git clone https://github.com/your-username/moviesearch.git
cd moviesearch
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Add your OMDb API key

Get a key from the [OMDb API](https://www.omdbapi.com/apikey.aspx), then create a `.env` file:

```dotenv
MOVIE_API_KEY=your_api_key_here
```

Never commit or share your `.env` file. Use `MOVIE_API_KEY` instead of the older `MOVIE-API-KEY` format.


### 5. Run the application

```bash
flask --app app run --debug
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in a browser.


### ✅ Run the Tests

The route tests use Flask's test client and mock the movie API, so they do not require a network connection or API key:

```bash
python -m unittest test.py -v
```

## 🔒 Error Handling and Security

* The API key is safely stored in `.env`.
* Movie searches use secure query parameters.
* Requests stop after eight seconds if the API does not respond.
* Users receive clear messages when something goes wrong.
* Jinja protects the page from unsafe movie data.


## 🌱 Future Improvements

- Add search suggestions while the user types
- Allow users to save favorite movies and create a watchlist
- Add user accounts and login
- Search by actor, genre, or release year
- Add popular and trending sections from an API that supports them
- Include trailers when available
- Add pagination for multiple search results

## 📄 License

This project is available for educational and personal use.
