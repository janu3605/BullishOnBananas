import asyncio
import os
import sys
from typing import Any

from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from absurd_oracle.config import load_config  # noqa: E402
from absurd_oracle.model import AbsurdModel  # noqa: E402
from absurd_oracle.recommendation import Recommender  # noqa: E402
from absurd_oracle.sources.animals import AnimalSource  # noqa: E402
from absurd_oracle.sources.celebrity import CelebritySource  # noqa: E402
from absurd_oracle.sources.horoscope import HoroscopeSource  # noqa: E402
from absurd_oracle.sources.lunar import LunarSource  # noqa: E402
from absurd_oracle.sources.memes import MemeSource  # noqa: E402
from absurd_oracle.sources.randomness import RandomSource  # noqa: E402
from absurd_oracle.sources.sports import SportsSource  # noqa: E402
from absurd_oracle.sources.stocks import StockBaselineSource  # noqa: E402
from absurd_oracle.sources.weather import WeatherSource  # noqa: E402

app = FastAPI(title="Absurd Oracle API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SOURCES = [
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


def build_prediction(ticker: str) -> dict[str, Any]:
    config = load_config()
    context = {"config": config}
    outputs = [source.get_output(ticker, context) for source in SOURCES]
    model = AbsurdModel()
    result = model.predict(outputs)
    rec = Recommender().recommend(result)

    return {
        "ticker": ticker,
        "score": rec.score,
        "confidence": rec.confidence,
        "action": rec.action,
        "rationale": rec.rationale,
        "notes": rec.notes,
        "features": result.combined_features,
    }


@app.get("/predict")
def predict(ticker: str = "BANANA") -> dict[str, Any]:
    return build_prediction(ticker)


@app.websocket("/ws")
async def ws_updates(socket: WebSocket) -> None:
    await socket.accept()
    ticker = "BANANA"
    try:
        while True:
            payload = build_prediction(ticker)
            await socket.send_json(payload)
            await asyncio.sleep(3)
    except Exception:
        await socket.close()
