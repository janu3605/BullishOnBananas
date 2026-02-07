# BullishOnBababas

This is a parody project that generates fake buy/sell signals from ridiculous data sources.

It now supports real-time data pulls (with API keys) for horoscopes, weather, memes/social, celebrity news,
sports scores, lunar phases, and stock baselines. If a key is missing, the source falls back to parody
randomness with a note in the output.

## Run

```bash
python main.py BANANA --seed 42
```

Charts are saved to `./output/` by default.

## Frontend + Backend

This repo includes a React + PixiJS + Chart.js frontend and a FastAPI backend.

Backend:

```bash
cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

The UI expects the API at `http://localhost:8000`.

## Real-Time API Keys (Optional but Recommended)

Set any of these environment variables to enable live data. You can use a `.env` file.

- `OPENWEATHER_API_KEY` (OpenWeatherMap current weather)
- `OPENWEATHER_CITY` (default `New York,US`)
- `NEWS_API_KEY` (NewsAPI top headlines)
- `X_BEARER_TOKEN` (X API v2 recent search)
- `REDDIT_USER_AGENT` (for Reddit JSON endpoints)
- `SPORTSDATA_API_KEY` (SportsDataIO)
- `SPORTSDATA_LEAGUE` (default `nfl`)
- `SPORTSDATA_ENDPOINT` (default `scores/json/NewsByTeam`)
- `SPORTSDATA_TEAM` (default `NE`)
- `ALPHAVANTAGE_API_KEY` (Alpha Vantage daily time series)
- `HOROSCOPE_SIGN` (default `aries`)
- `HOROSCOPE_API_KEY` (Vedika horoscope API)

## Example

```bash
copy .env.example .env
notepad .env
python main.py BANANA
```
