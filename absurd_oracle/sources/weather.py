import random
from .base import BaseSource, SourceOutput
from ..http import safe_get_json
from ..utils import clamp

class WeatherSource(BaseSource):
    name = "Weather Reports"

    def get_output(self, ticker: str, context: dict) -> SourceOutput:
        config = context.get("config")
        city = getattr(config, "openmeteo_city", "New York,US")
        temp_unit = getattr(config, "openmeteo_temp_unit", "celsius")
        forecast_base = getattr(
            config, "openmeteo_forecast_base_url", "https://api.open-meteo.com/v1/forecast"
        )
        geocode_base = getattr(
            config,
            "openmeteo_geocoding_base_url",
            "https://geocoding-api.open-meteo.com/v1/search",
        )

        geo, geo_error = safe_get_json(geocode_base, params={"name": city, "count": 1})
        if geo and isinstance(geo, dict) and geo.get("results"):
            place = geo["results"][0]
            lat = place.get("latitude")
            lon = place.get("longitude")
            if lat is not None and lon is not None:
                data, error = safe_get_json(
                    forecast_base,
                    params={
                        "latitude": lat,
                        "longitude": lon,
                        "current_weather": "true",
                        "temperature_unit": temp_unit,
                    },
                )
                if data and isinstance(data, dict) and data.get("current_weather"):
                    current = data["current_weather"]
                    temp = float(current.get("temperature", 15))
                    wind = float(current.get("windspeed", 0))
                    score = clamp((temp - 15) / 20.0 - (wind / 100.0))
                    narrative = (
                        f"Open-Meteo weather in {city}: {temp:.1f} {temp_unit},"
                        f" wind {wind:.0f}. Score {score:.2f}."
                    )
                    return SourceOutput(self.name, score, {"temp_influence": score}, narrative)
        else:
            error = geo_error or "geocoding failed"

        weather = random.choice(["sunny", "rainy", "stormy", "foggy", "apocalyptic"])
        temp = random.randint(-10, 40)
        score = (temp - 15) / 30.0
        narrative = (
            f"Open-Meteo offline ({error}). Using pretend {weather} at {temp}C."
            f" Score {score:.2f}."
        )
        return SourceOutput(self.name, score, {"temp_influence": score}, narrative)
