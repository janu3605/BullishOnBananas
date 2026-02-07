import argparse
import random

from dotenv import load_dotenv

from .model import AbsurdModel
from .recommendation import Recommender
from .visualize import Visualizer
from .config import load_config
from .sources.horoscope import HoroscopeSource
from .sources.weather import WeatherSource
from .sources.memes import MemeSource
from .sources.celebrity import CelebritySource
from .sources.sports import SportsSource
from .sources.randomness import RandomSource
from .sources.animals import AnimalSource
from .sources.lunar import LunarSource
from .sources.stocks import StockBaselineSource

DEFAULT_SOURCES = [
    HoroscopeSource(),
    WeatherSource(),
    MemeSource(),
    CelebritySource(),
    SportsSource(),
    RandomSource(),
    AnimalSource(),
    LunarSource(),
    StockBaselineSource(),
]


def run_oracle() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser(description="Absurd Oracle Stock Predictor (parody)")
    parser.add_argument("ticker", nargs="?", default="BANANA", help="Fake stock ticker")
    parser.add_argument("--seed", type=int, default=None, help="Random seed for reproducibility")
    parser.add_argument("--days", type=int, default=10, help="Days for fake price series")
    parser.add_argument("--output-dir", default="output", help="Directory for charts")
    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    config = load_config()
    context = {"config": config}

    outputs = []
    for source in DEFAULT_SOURCES:
        outputs.append(source.get_output(args.ticker, context))

    model = AbsurdModel()
    result = model.predict(outputs)
    recommender = Recommender()
    rec = recommender.recommend(result)

    print("\n=== Absurd Oracle Prediction ===")
    print(f"Ticker: {args.ticker}")
    print(f"Score: {rec.score:.2f}")
    print(f"Action: {rec.action}")
    print(f"Confidence: {rec.confidence:.2f}")
    print(f"Reason: {rec.rationale}")
    print("\n--- Source Narratives ---")
    for note in rec.notes:
        print(f"- {note}")

    viz = Visualizer(output_dir=args.output_dir)
    chart_path = viz.plot(args.ticker, result.combined_features, rec, days=args.days)
    print(f"\nChart saved to: {chart_path}")
