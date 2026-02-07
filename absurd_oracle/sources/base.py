from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class SourceOutput:
    name: str
    score: float
    features: Dict[str, float]
    narrative: str

class BaseSource:
    name = "base"

    def get_output(self, ticker: str, context: Dict[str, Any]) -> SourceOutput:
        raise NotImplementedError("Source must implement get_output")
