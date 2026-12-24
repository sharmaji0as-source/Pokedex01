# Pokédex App

A web app built with Flask. You can search a Pokémon by name and see its image, height, weight, types, abilities and base stats. You can also compare two Pokémon side by side, and the higher stats are highlighted. The data comes from PokeAPI.

**Live Demo:** https://pokedex01-pvel.onrender.com

> The app runs on free hosting, so the first load can take 30 to 60 seconds.

## Screenshots

![Search page](screenshots/search.png)

![Compare page](Screenshots\compare.png)

## Features

- Search any Pokémon by name (capital letters and extra spaces are handled)
- Shows image, height, weight, types, abilities and base stats
- Compare two Pokémon side by side, with the higher stat highlighted in green
- Simple in-memory cache: searching the same Pokémon again does not call the API again
- Separate error messages for "Pokémon not found" and "API or internet problem"
- 5 second timeout on API calls, so the app does not hang
- 13 automated tests that run without internet (API calls are mocked)

## Tech Used

- Python
- Flask and Jinja2 templates
- Requests
- HTML and CSS
- PokeAPI
- pytest
- Git, GitHub and Render

## Project Structure

```
Pokedex.app/
├── app.py              # Flask routes: search page and compare page
├── api_client.py       # PokeAPI calls, cache and custom error
├── templates/
│   ├── index.html      # search page
│   └── compare.html    # compare page
├── static/
│   └── style.css       # styling
├── tests/
│   ├── test_api_client.py
│   └── test_app.py
├── screenshots/
├── requirements.txt
└── README.md
```

## How to Run Locally

1. Clone the repository
   ```
   git clone https://github.com/sharmaji0as-source/Pokedex01.git
   cd Pokedex01
   ```
2. Create and activate a virtual environment
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
   On Mac or Linux, use `source venv/bin/activate`.
3. Install the requirements
   ```
   pip install -r requirements.txt
   ```
4. Start the app
   ```
   python app.py
   ```
5. Open `http://127.0.0.1:5000` in your browser. For the compare page, open `/compare`.

No API key is needed.

## How It Works

1. The user types a Pokémon name in the search box.
2. Flask reads the name and calls `get_pokemon()` from `api_client.py`.
3. `get_pokemon()` cleans the name and checks the cache. If the Pokémon is already there, it returns it without calling the API.
4. If not, it sends a request to PokeAPI with a 5 second timeout.
5. A 404 response means the Pokémon was not found. Other request problems raise a custom `PokemonApiError`.
6. Only the needed fields (name, height, weight, image, types, abilities, stats) are taken from the large JSON response and sent to the template.
7. On the compare page, the template checks each stat of both Pokémon and highlights the higher one.

## Tests

Run all tests from the project folder:

```
python -m pytest -v
```

The tests use mocked API responses, so they run fast and do not need internet. They cover empty names, a valid Pokémon, not found (404), API errors, the cache, and the Flask pages.

## What I Learned

- Calling a third-party API with `requests` and reading nested JSON
- Handling timeouts, status codes and errors with `try/except` and a custom exception
- Adding a simple cache with a dictionary
- Flask routes, query parameters and Jinja templates
- Writing tests with pytest, `monkeypatch` and mocks
- Using Git and GitHub, and deploying a Flask app on Render

## Limitations and Future Improvements

- The cache is in memory, so it clears when the app restarts and has no size limit
- Different colours for every Pokémon type
- Custom 404 and 500 error pages
- Autocomplete for Pokémon names