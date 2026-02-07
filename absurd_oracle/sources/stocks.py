import random
from .base import BaseSource, SourceOutput
from ..http import safe_get_json
from ..utils import clamp

class StockBaselineSource(BaseSource):
    name = "Stock Market Data (Baseline Parody)"

    def get_output(self, ticker: str, context: dict) -> SourceOutput:
        config = context.get("config")
        api_key = getattr(config, "alpha_vantage_key", None)

        if api_key:
            data, error = safe_get_json(
                "https://www.alphavantage.co/query",
                params={
                    "function": "TIME_SERIES_DAILY",
                    "symbol": ticker,
                    "outputsize": "compact",
                    "apikey": api_key,
                },
            )
            if data and isinstance(data, dict) and data.get("Time Series (Daily)"):
                series = data["Time Series (Daily)"]
                dates = sorted(series.keys(), reverse=True)
                if len(dates) >= 2:
                    latest = float(series[dates[0]]["4. close"])
                    previous = float(series[dates[1]]["4. close"])
                    daily_return = (latest / previous) - 1.0
                    score = clamp(daily_return * 10)
                    narrative = (
                        f"{ticker} moved {daily_return * 100:.2f}%."
                        f" Baseline parody score {score:.2f}."
                    )
                    return SourceOutput(self.name, score, {"baseline_trend": score}, narrative)
        else:
            error = "no ALPHAVANTAGE_API_KEY"

        trend = random.uniform(-1.0, 1.0)
        narrative = f"Stock API missing ({error}). Baseline trend {trend:.2f} by vibes-only TA."
        return SourceOutput(self.name, trend, {"baseline_trend": trend}, narrative)
