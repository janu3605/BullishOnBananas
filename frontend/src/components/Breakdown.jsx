export default function Breakdown({ sources, values, showWeights }) {
  return (
    <div className="panel-card">
      <h3>Contribution Breakdown</h3>
      <div className="breakdown">
        {sources.map((source) => {
          const value = values[source.id] ?? 0;
          const percentage = Math.round(((value + 1) / 2) * 100);
          return (
            <div className="break-row" key={source.id}>
              <span>{source.name}</span>
              <div className="break-bar">
                <div className="break-fill" style={{ width: `${percentage}%` }} />
              </div>
              {showWeights ? <span className="break-value">{value.toFixed(2)}</span> : null}
            </div>
          );
        })}
      </div>
    </div>
  );
}
