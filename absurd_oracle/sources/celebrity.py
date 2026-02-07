import random
from .base import BaseSource, SourceOutput
from ..http import safe_get_json
from ..utils import clamp

class CelebritySource(BaseSource):
    name = "Celebrity News"

    def get_output(self, ticker: str, context: dict) -> SourceOutput:
        config = context.get("config")
        base_url = getattr(config, "freenews_base_url", "https://freenewsapi.com")
        endpoint = getattr(config, "freenews_endpoint", "/api/v1/latest")
        query = getattr(config, "freenews_query", "celebrity OR hollywood OR music")

        url = f"{base_url}{endpoint}"
        data, error = safe_get_json(url, params={"q": query})
        if data and isinstance(data, dict):
            articles = data.get("articles") or data.get("data") or []
            if isinstance(articles, list) and articles:
                headline = articles[0].get("title", "A celebrity did something")
                count = len(articles)
                score = clamp((count / 10.0) - 0.3)
                narrative = f"FreeNews headline: {headline[:80]}... Sentiment {score:.2f}."
                return SourceOutput(self.name, score, {"celebrity_sentiment": score}, narrative)

        celebs = ["A-list actor", "pop star", "tech billionaire", "reality icon", "sports legend"]
        celeb = random.choice(celebs)
        scandal = random.choice(["breakup", "new album", "mystery tweet", "surprise cameo", "sneaker drop"])
        score = random.uniform(-1.0, 1.0)
        narrative = f"FreeNews API missing ({error}). {celeb} caused a {scandal}. Sentiment {score:.2f}."
        return SourceOutput(self.name, score, {"celebrity_sentiment": score}, narrative)
