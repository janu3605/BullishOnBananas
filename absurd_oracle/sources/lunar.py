import random
from .base import BaseSource, SourceOutput
from ..http import safe_get_json
from ..utils import clamp

class LunarSource(BaseSource):
    name = "Lunar Phases"

    def get_output(self, ticker: str, context: dict) -> SourceOutput:
        config = context.get("config")
        base_url = getattr(
            config, "phase_moon_base_url", "https://api.phaseofthemoontoday.com/v1"
        )
        data, error = safe_get_json(f"{base_url}/current")

        if data and isinstance(data, dict) and data.get("phase"):
            phase = data.get("phase", "mystery moon")
            illumination = float(data.get("illumination", 50)) / 100.0
            score = clamp(illumination * 2 - 1)
            narrative = f"Moon phase {phase} with {illumination:.2f} glow. Score {score:.2f}."
            return SourceOutput(self.name, score, {"lunar_phase": score}, narrative)

        phases = ["new moon", "waxing crescent", "first quarter", "full moon", "waning gibbous"]
        phase = random.choice(phases)
        score = random.uniform(-1.0, 1.0)
        narrative = f"Moon API failed ({error}). Pretend phase {phase}. Score {score:.2f}."
        return SourceOutput(self.name, score, {"lunar_phase": score}, narrative)
