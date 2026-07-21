# Restaurant Recommender

A Python app that recommends restaurants based on your food craving, budget, distance, party size, and vibe — with **live restaurant data from the Google Places API (New)**, or a curated demo dataset when you just want to test it out.

Built as a hands-on project to practice API integration, data modeling, and building a clean, swappable data layer.

## Features

- 🌐 **Live data mode** — pulls real, current restaurants for any city via Google Places API (New)
- 📦 **Demo data mode** — a hand-curated fallback dataset, no API key required to try the app
- 📍 **Location search** — search any city, not just one hardcoded location
- 🗺️ **Google Maps links + addresses** on every result
- 🎯 **Weighted match scoring** — food type, budget, distance, dine-in/take-out, party size, and vibe (casual vs. date night) all factor into a 0–100 match score
- 📊 **Visual results** — bar chart of top matches, plus a sortable table of every restaurant that matched
- 🖥️ Two interfaces: a Streamlit web UI (`Streamlit_UI.py`) and a command-line version (`main.py`)

## Architecture

The app is built around a **swappable data-source pattern**: the recommendation engine (`recommender.py`) doesn't know or care whether its restaurant data came from a hardcoded list or a live API call — it just expects a list of dictionaries in a specific shape.

```
restaurants.py    →  hardcoded demo data
places_api.py     →  live data, translated from Google's schema into the app's internal format
                          ↓
recommender.py    →  scores restaurants against user preferences (works with either source)
                          ↓
Streamlit_UI.py / main.py  →  display results
```

This means the entire app works identically regardless of data source — swapping `restaurants` for `get_restaurants(...)` in the UI layer is a one-line change, because `places_api.py` handles all the translation (price levels, service types, missing fields, etc.) before the data ever reaches the recommender.

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/SLZ-AP/Restaurant-Recommender.git
cd Restaurant-Recommender
```

**2. Create a virtual environment and install dependencies**
```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

**3. Get a Google Places API key**
- Create a project in [Google Cloud Console](https://console.cloud.google.com)
- Enable **Places API (New)**
- Create an API key and restrict it to Places API (New) only

**4. Add your key**

Create a file named `.env` in the project root:
```
GOOGLE_PLACES_API_KEY=your_key_here
```

> `.env` is already in `.gitignore` — your key is never committed. See `.env.example` for the expected format.

**5. Run it**

Web UI:
```bash
python -m streamlit run Streamlit_UI.py
```

Command line:
```bash
python main.py
```

## Tech Stack

Python · Streamlit · Google Places API (New) · Pandas · Matplotlib

## Notes

- Live mode requires an active Google Cloud billing account (Google's free trial credit comfortably covers normal usage of this app)
- Demo mode requires no API key at all — great for a quick look without any setup
