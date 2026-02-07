def clamp(value: float, low: float = -1.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


def simple_sentiment(text: str) -> float:
    positives = {"bull", "win", "moon", "gain", "love", "up", "boom", "rocket", "surge"}
    negatives = {"bear", "loss", "down", "crash", "drop", "fear", "sad", "dump"}
    words = {word.strip(".,!?").lower() for word in text.split()}
    pos = len(words & positives)
    neg = len(words & negatives)
    if pos + neg == 0:
        return 0.0
    return (pos - neg) / (pos + neg)
