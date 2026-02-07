import random
from .base import BaseSource, SourceOutput
from ..http import safe_get_json
from ..utils import clamp, simple_sentiment

class HoroscopeSource(BaseSource):
    name = "Horoscopes"

    def get_output(self, ticker: str, context: dict) -> SourceOutput:
        config = context.get("config")
        sign = getattr(config, "horoscope_sign", "aries")
        api_key = getattr(config, "horoscope_api_key", None)
        base_url = getattr(config, "horoscope_base_url", "https://api.vedika.io/v2/western/horoscope")

        if api_key:
            data, error = safe_get_json(
                f"{base_url}/{sign}",
                headers={"x-api-key": api_key},
            )
            if data and isinstance(data, dict) and data.get("horoscope"):
                text = data["horoscope"]
                score = clamp(simple_sentiment(text))
                narrative = f"{sign.title()} horoscope says: '{text[:80]}...' Score {score:.2f}."
                return SourceOutput(self.name, score, {"zodiac_score": score}, narrative)
        else:
            error = "no HOROSCOPE_API_KEY"

        mood = random.choice(["bullish", "bearish", "confused", "dramatic", "mysterious"])
        score = random.uniform(-1.0, 1.0)
        narrative = f"Horoscope API missing ({error}). Falling back to {mood} stars at {score:.2f}."
        return SourceOutput(self.name, score, {"zodiac_score": score}, narrative)
