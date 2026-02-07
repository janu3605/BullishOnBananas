import { useEffect, useMemo, useState } from "react";
import { SOURCES } from "./data/sources.js";
import SignalCard from "./components/SignalCard.jsx";
import ChartPanel from "./components/ChartPanel.jsx";
import Breakdown from "./components/Breakdown.jsx";
import ChatPanel from "./components/ChatPanel.jsx";

const API_URL = "http://localhost:8000";

export default function App() {
  const [mode, setMode] = useState("market");
  const [ticker, setTicker] = useState("BANANA");
  const [selected, setSelected] = useState("horoscope");
  const [activeSources, setActiveSources] = useState(
    () => new Set(SOURCES.map((source) => source.id))
  );
  const [values, setValues] = useState({});
  const [prediction, setPrediction] = useState({
    score: 0,
    action: "HOLD",
    confidence: 0.4,
    note: "Market dipped because cats were sleepy."
  });
  const [log, setLog] = useState([
    "Absurd Oracle booted.",
    "Awaiting your command, market traveler."
  ]);
  const [status, setStatus] = useState("Idle");

  const filteredSources = useMemo(
    () => SOURCES.filter((source) => activeSources.has(source.id)),
    [activeSources]
  );

  const pushLog = (line) => {
    setLog((prev) => [line, ...prev].slice(0, 12));
  };

  const fetchPrediction = async () => {
    setStatus("Scanning...");
    try {
      const target = mode === "market" ? "BANANA" : ticker || "BANANA";
      const response = await fetch(`${API_URL}/predict?ticker=${target}`);
      const data = await response.json();
      setPrediction({
        score: data.score,
        action: data.action,
        confidence: data.confidence,
        note: data.rationale
      });

      const newValues = {};
      Object.entries(data.features || {}).forEach(([key, value]) => {
        if (key.includes("zodiac")) newValues.horoscope = value;
        if (key.includes("temp")) newValues.weather = value;
        if (key.includes("meme")) newValues.memes = value;
        if (key.includes("celebrity")) newValues.celebrity = value;
        if (key.includes("sports")) newValues.sports = value;
        if (key.includes("rng")) newValues.randomness = value;
        if (key.includes("animal")) newValues.animals = value;
        if (key.includes("lunar")) newValues.lunar = value;
        if (key.includes("baseline")) newValues.stocks = value;
      });
      setValues(newValues);
      pushLog(`Absurd Oracle says: ${data.action}. ${data.rationale}`);
      setStatus("Online");
    } catch (error) {
      pushLog("Prediction failed. The oracle is sulking.");
      setStatus("Offline");
    }
  };

  useEffect(() => {
    fetchPrediction();
  }, []);

  return (
    <div className="app">
      <header className="top-bar">
        <div className="brand">
          <div className="logo">AO</div>
          <div>
            <div className="title">Absurd Oracle</div>
            <div className="subtitle">Retro Pokédex Market Predictor</div>
          </div>
        </div>
        <nav className="nav">
          <button className="nav-btn">Home</button>
          <button className="nav-btn">Predictions</button>
          <button className="nav-btn">History</button>
          <button className="nav-btn">Settings</button>
        </nav>
        <div className="mode">
          <label className="mode-label">Mode</label>
          <select value={mode} onChange={(event) => setMode(event.target.value)}>
            <option value="market">General Market</option>
            <option value="ticker">Specific Ticker</option>
          </select>
          <input
            value={ticker}
            onChange={(event) => setTicker(event.target.value.toUpperCase())}
            placeholder="AAPL"
          />
          <button className="scan-btn" onClick={fetchPrediction}>
            Scan
          </button>
        </div>
      </header>

      <main className="main">
        <section className="grid-panel">
          <div className="panel-header">
            <h2>Signal Grid</h2>
          </div>
          <div className="card-grid">
            {SOURCES.map((source) => (
              <SignalCard
                key={source.id}
                source={source}
                value={values[source.id] ?? 0}
                active={activeSources.has(source.id)}
                onToggle={() => {
                  setActiveSources((prev) => {
                    const next = new Set(prev);
                    if (next.has(source.id)) {
                      next.delete(source.id);
                    } else {
                      next.add(source.id);
                    }
                    return next;
                  });
                }}
                onSelect={() => {
                  setSelected(source.id);
                  pushLog(`${source.name} channel opened. ${source.icon} is glowing.`);
                }}
              />
            ))}
          </div>
        </section>

        <section className="right-panel">
          <ChartPanel prediction={prediction} />
          <Breakdown sources={filteredSources} values={values} showWeights />
        </section>
      </main>

      <ChatPanel
        status={status}
        log={log}
        prompt={
          selected
            ? `Selected ${selected}. Ask the oracle for a prophecy.`
            : "Select a source to hear its prophecy."
        }
      />
    </div>
  );
}
