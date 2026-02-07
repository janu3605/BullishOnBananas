import random
from .base import BaseSource, SourceOutput
from ..http import safe_get_json
from ..utils import clamp

class MemeSource(BaseSource):
    name = "Memes & Social Trends"

    def get_output(self, ticker: str, context: dict) -> SourceOutput:
        config = context.get("config")
        bearer = getattr(config, "x_bearer_token", None)
        x_query = getattr(config, "x_query", "meme OR stonks OR doge lang:en -is:retweet")

        if bearer:
            data, error = safe_get_json(
                "https://api.twitter.com/2/tweets/search/recent",
                headers={"Authorization": f"Bearer {bearer}"},
                params={"query": x_query, "max_results": 25},
            )
            if data and isinstance(data, dict) and data.get("data"):
                count = len(data["data"])
                score = clamp((count / 20.0) - 0.5)
                narrative = f"X meme pulse: {count} recent hits. Trend score {score:.2f}."
                return SourceOutput(self.name, score, {"meme_trend": score}, narrative)
        else:
            error = "no X_BEARER_TOKEN"

        subreddit = getattr(config, "meme_subreddit", "memes")
        base = getattr(config, "reddit_base_url", "https://www.reddit.com")
        user_agent = getattr(config, "reddit_user_agent", "BullishOnBababas/1.0")
        data, reddit_error = safe_get_json(
            f"{base}/r/{subreddit}/hot.json",
            headers={"User-Agent": user_agent},
            params={"limit": 10, "raw_json": 1},
        )
        if data and isinstance(data, dict) and data.get("data"):
            posts = data["data"].get("children", [])
            scores = [post["data"].get("score", 0) for post in posts]
            avg = sum(scores) / max(1, len(scores))
            score = clamp((avg / 5000.0) - 0.2)
            narrative = (
                f"Reddit r/{subreddit} average upvotes {avg:.0f}. Trend score {score:.2f}."
            )
            return SourceOutput(self.name, score, {"meme_trend": score}, narrative)

        meme = random.choice(["stonks", "doge", "yolo", "diamond hands", "bagholder"])
        trend = random.uniform(-1.0, 1.0)
        narrative = (
            f"Social APIs failed ({error}; {reddit_error}). "
            f"Using fallback meme {meme} at {trend:.2f}."
        )
        return SourceOutput(self.name, trend, {"meme_trend": trend}, narrative)
