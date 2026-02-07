from dataclasses import dataclass
import os


@dataclass
class OracleConfig:
    openmeteo_city: str
    openmeteo_temp_unit: str
    openmeteo_forecast_base_url: str
    openmeteo_geocoding_base_url: str
    freenews_base_url: str
    freenews_endpoint: str
    freenews_query: str
    x_bearer_token: str | None
    x_query: str
    reddit_user_agent: str
    reddit_base_url: str
    meme_subreddit: str
    animal_subreddit: str
    sportsrc_base_url: str
    sportsrc_category: str
    sportsrc_league_filter: str
    phase_moon_base_url: str
    alpha_vantage_key: str | None
    horoscope_sign: str
    horoscope_api_key: str | None
    horoscope_base_url: str


def _get_env(name: str, default: str | None = None) -> str | None:
    value = os.getenv(name)
    if value is None or value == "":
        return default
    return value


def load_config() -> OracleConfig:
    return OracleConfig(
        openmeteo_city=_get_env("OPENMETEO_CITY", "New York,US") or "New York,US",
        openmeteo_temp_unit=_get_env("OPENMETEO_TEMP_UNIT", "celsius") or "celsius",
        openmeteo_forecast_base_url=_get_env(
            "OPENMETEO_FORECAST_BASE_URL", "https://api.open-meteo.com/v1/forecast"
        )
        or "https://api.open-meteo.com/v1/forecast",
        openmeteo_geocoding_base_url=_get_env(
            "OPENMETEO_GEOCODING_BASE_URL",
            "https://geocoding-api.open-meteo.com/v1/search",
        )
        or "https://geocoding-api.open-meteo.com/v1/search",
        freenews_base_url=_get_env("FREENEWS_BASE_URL", "https://freenewsapi.com")
        or "https://freenewsapi.com",
        freenews_endpoint=_get_env("FREENEWS_ENDPOINT", "/api/v1/latest")
        or "/api/v1/latest",
        freenews_query=_get_env("FREENEWS_QUERY", "celebrity OR hollywood OR music")
        or "celebrity OR hollywood OR music",
        x_bearer_token=_get_env("X_BEARER_TOKEN"),
        x_query=_get_env("X_QUERY", "meme OR stonks OR doge lang:en -is:retweet")
        or "meme OR stonks OR doge lang:en -is:retweet",
        reddit_user_agent=_get_env(
            "REDDIT_USER_AGENT", "BullishOnBababas/1.0 (parody bot)"
        )
        or "BullishOnBababas/1.0 (parody bot)",
        reddit_base_url=_get_env("REDDIT_BASE_URL", "https://www.reddit.com")
        or "https://www.reddit.com",
        meme_subreddit=_get_env("MEME_SUBREDDIT", "memes") or "memes",
        animal_subreddit=_get_env("ANIMAL_SUBREDDIT", "aww") or "aww",
        sportsrc_base_url=_get_env("SPORTSRC_BASE_URL", "https://api.sportsrc.org/")
        or "https://api.sportsrc.org/",
        sportsrc_category=_get_env("SPORTSRC_CATEGORY", "football") or "football",
        sportsrc_league_filter=_get_env("SPORTSRC_LEAGUE_FILTER", "NBA")
        or "NBA",
        phase_moon_base_url=_get_env(
            "PHASE_MOON_BASE_URL", "https://api.phaseofthemoontoday.com/v1"
        )
        or "https://api.phaseofthemoontoday.com/v1",
        alpha_vantage_key=_get_env("ALPHAVANTAGE_API_KEY"),
        horoscope_sign=_get_env("HOROSCOPE_SIGN", "aries") or "aries",
        horoscope_api_key=_get_env("HOROSCOPE_API_KEY"),
        horoscope_base_url=_get_env(
            "HOROSCOPE_BASE_URL", "https://api.vedika.io/v2/western/horoscope"
        )
        or "https://api.vedika.io/v2/western/horoscope",
    )
