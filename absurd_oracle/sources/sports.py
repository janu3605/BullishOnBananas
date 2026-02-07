import random
from .base import BaseSource, SourceOutput
from ..http import safe_get_json
from ..utils import clamp

class SportsSource(BaseSource):
    name = "Sports Scores"

    def get_output(self, ticker: str, context: dict) -> SourceOutput:
        config = context.get("config")
        base_url = getattr(config, "sportsrc_base_url", "https://api.sportsrc.org/")
        category = getattr(config, "sportsrc_category", "football")
        league_filter = getattr(config, "sportsrc_league_filter", "NBA")

        data, error = safe_get_json(base_url, params={"type": "matches", "category": category})
        if data and isinstance(data, dict) and data.get("data"):
            matches = data.get("data", [])
            if league_filter:
                matches = [
                    match
                    for match in matches
                    if league_filter.lower() in str(match.get("league", "")).lower()
                ]
            count = len(matches)
            score = clamp((count / 8.0) - 0.4)
            narrative = f"SportSRC {category} feed has {count} matches. Vibe {score:.2f}."
            return SourceOutput(self.name, score, {"sports_vibe": score}, narrative)

        teams = ["Tigers", "Falcons", "Sharks", "Wizards", "Comets"]
        team = random.choice(teams)
        score_delta = random.randint(-20, 20)
        score = score_delta / 20.0
        narrative = f"SportSRC API missing ({error}). {team} differential {score_delta}. Vibe {score:.2f}."
        return SourceOutput(self.name, score, {"sports_vibe": score}, narrative)
