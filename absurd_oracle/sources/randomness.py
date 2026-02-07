import random
from .base import BaseSource, SourceOutput

class RandomSource(BaseSource):
    name = "Random Number Generators"

    def get_output(self, ticker: str, context: dict) -> SourceOutput:
        rng = random.random()
        score = rng * 2 - 1
        narrative = f"Quantum dice rolled {rng:.3f}. Score {score:.2f}."
        return SourceOutput(self.name, score, {"rng": score}, narrative)
