import random
from .base import BaseSource, SourceOutput
from ..http import safe_get_json
from ..utils import clamp

class AnimalSource(BaseSource):
    name = "Animal Behavior"

    def get_output(self, ticker: str, context: dict) -> SourceOutput:
        config = context.get("config")
        subreddit = getattr(config, "animal_subreddit", "aww")
        base = getattr(config, "reddit_base_url", "https://www.reddit.com")
        user_agent = getattr(config, "reddit_user_agent", "BullishOnBababas/1.0")

        data, error = safe_get_json(
            f"{base}/r/{subreddit}/hot.json",
            headers={"User-Agent": user_agent},
            params={"limit": 10, "raw_json": 1},
        )
        if data and isinstance(data, dict) and data.get("data"):
            posts = data["data"].get("children", [])
            scores = [post["data"].get("score", 0) for post in posts]
            avg = sum(scores) / max(1, len(scores))
            score = clamp((avg / 4000.0) - 0.2)
            narrative = (
                f"Animal watchers saw r/{subreddit} average {avg:.0f} upvotes."
                f" Omen score {score:.2f}."
            )
            return SourceOutput(self.name, score, {"animal_omen": score}, narrative)

        animals = ["octopus", "goldfish", "cat", "dog", "raven"]
        animal = random.choice(animals)
        action = random.choice(["blinked", "spun", "stared", "sneezed", "escaped"])
        score = random.uniform(-1.0, 1.0)
        narrative = f"Animal API failed ({error}). Our {animal} {action}. Score {score:.2f}."
        return SourceOutput(self.name, score, {"animal_omen": score}, narrative)
