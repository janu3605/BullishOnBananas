export default function ChatPanel({ status, log, prompt }) {
  return (
    <section className="chat-panel">
      <div className="chat-header">
        <span>Absurd Oracle Terminal</span>
        <span className="status">{status}</span>
      </div>
      <div className="chat-log">
        {log.map((entry, index) => (
          <div className="chat-entry" key={`${entry}-${index}`}>
            {entry}
          </div>
        ))}
      </div>
      <div className="chat-input">
        <span className="prompt">&gt;</span>
        <span>{prompt}</span>
      </div>
    </section>
  );
}
