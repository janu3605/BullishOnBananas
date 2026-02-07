from dataclasses import dataclass
from typing import List
from .model import ModelResult

@dataclass
class Recommendation:
    action: str
    rationale: str
    confidence: float
    score: float
    notes: List[str]

class Recommender:
    def recommend(self, result: ModelResult) -> Recommendation:
        if result.score > 0.25:
            action = "BUY"
            rationale = "The cosmos, memes, and a suspiciously optimistic goldfish agree."
        elif result.score < -0.25:
            action = "SELL"
            rationale = "Mercury is in retrograde and the octopus has spoken."
        else:
            action = "HOLD"
            rationale = "Signals are arguing loudly; best to sip tea and wait."

        return Recommendation(
            action=action,
            rationale=rationale,
            confidence=result.confidence,
            score=result.score,
            notes=result.notes,
        )
