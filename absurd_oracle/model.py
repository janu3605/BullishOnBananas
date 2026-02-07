import random
from dataclasses import dataclass
from typing import Dict, List
from .sources.base import SourceOutput

@dataclass
class ModelResult:
    score: float
    confidence: float
    combined_features: Dict[str, float]
    notes: List[str]

class AbsurdModel:
    def __init__(self, weights: Dict[str, float] | None = None):
        default_weights = {"baseline_trend": 2.5}
        self.weights = {**default_weights, **(weights or {})}

    def predict(self, outputs: List[SourceOutput]) -> ModelResult:
        combined = {}
        weighted_sum = 0.0
        total_weight = 0.0
        notes = []

        for out in outputs:
            for key, val in out.features.items():
                combined[key] = val
                weight = self.weights.get(key, 1.0)
                weighted_sum += val * weight
                total_weight += abs(weight)
            notes.append(out.narrative)

        if total_weight == 0:
            total_weight = 1.0

        noise = random.uniform(-0.2, 0.2)
        score = (weighted_sum / total_weight) + noise
        score = max(-1.0, min(1.0, score))
        confidence = min(1.0, 0.3 + abs(score))
        return ModelResult(score=score, confidence=confidence, combined_features=combined, notes=notes)
