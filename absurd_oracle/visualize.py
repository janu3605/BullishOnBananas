import os
import random
from datetime import datetime, timedelta
from typing import Dict, List

import matplotlib.pyplot as plt

from .recommendation import Recommendation

ABSURD_ANNOTATIONS = [
    "Chart shows a rare double-llama pattern.",
    "The line screams 'banana'.",
    "Volatility fueled by meme magic.",
    "Technical analysis by tea leaves: inconclusive.",
    "The trend looks like a confused seahorse.",
]

class Visualizer:
    def __init__(self, output_dir: str = "output"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def _fake_price_series(self, days: int, base: float, score: float) -> List[float]:
        series = [base]
        for _ in range(1, days):
            drift = score * 0.5
            shock = random.uniform(-0.8, 0.8)
            series.append(max(1.0, series[-1] + drift + shock))
        return series

    def plot(self, ticker: str, features: Dict[str, float], rec: Recommendation, days: int = 10) -> str:
        now = datetime.now()
        dates = [now - timedelta(days=days - i - 1) for i in range(days)]
        series = self._fake_price_series(days, base=100.0, score=rec.score)

        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

        # Bar chart of signals
        labels = list(features.keys())
        values = [features[k] for k in labels]
        ax1.barh(labels, values, color="#ffcc66")
        ax1.axvline(0, color="#333", linewidth=1)
        ax1.set_title(f"Absurd Signal Strengths for {ticker}")
        ax1.set_xlim(-1.1, 1.1)

        # Line chart of fake price trajectory
        ax2.plot(dates, series, color="#3366cc", linewidth=2)
        ax2.set_title("Totally Legit Price Projection")
        ax2.set_ylabel("Price (pretend USD)")
        ax2.grid(True, linestyle="--", alpha=0.4)

        annotation = random.choice(ABSURD_ANNOTATIONS)
        ax2.annotate(
            annotation,
            xy=(dates[-1], series[-1]),
            xytext=(dates[-1], series[-1] + 5),
            arrowprops=dict(arrowstyle="->", color="#cc3333"),
            color="#cc3333",
        )

        fig.suptitle(f"{rec.action} with {rec.confidence:.2f} confidence", fontsize=14)
        fig.tight_layout(rect=[0, 0, 1, 0.96])

        filename = f"{ticker}_absurd_oracle.png"
        path = os.path.join(self.output_dir, filename)
        fig.savefig(path)
        plt.close(fig)
        return path
