import PixelCanvas from "./PixelCanvas.jsx";

export default function SignalCard({ source, value, active, onToggle, onSelect }) {
  const percentage = Math.round(((value + 1) / 2) * 100);

  return (
    <div className={`signal-card ${active ? "active" : ""}`} onClick={onSelect}>
      <div className="card-top">
        <PixelCanvas color={source.color} label={source.icon} />
        <button
          className="toggle-btn"
          onClick={(event) => {
            event.stopPropagation();
            onToggle();
          }}
        >
          {active ? "ON" : "OFF"}
        </button>
      </div>
      <div className="card-title">{source.name}</div>
      <div className="meter">
        <div className="meter-fill" style={{ width: `${percentage}%` }} />
      </div>
    </div>
  );
}
