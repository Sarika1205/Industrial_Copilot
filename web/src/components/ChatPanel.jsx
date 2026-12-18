import { useEffect, useRef, useState } from "react";
import WorkOrderTag from "./WorkOrderTag.jsx";

const STARTERS = [
  "Why is PRS-07 running hot?",
  "Walk me through LOTO for PMP-11",
  "Check CMP-02 for the last 24h",
];

const CHIP = { search_manuals: "manuals", detect_anomaly: "anomaly", create_ticket: "ticket" };
const CITE = /\[([^\]\[§]+?)\s*§\s*([^\]]+?)\]/g;

function withCitations(text) {
  const parts = [];
  let last = 0;
  for (const m of text.matchAll(CITE)) {
    if (m.index > last) parts.push(text.slice(last, m.index));
    parts.push(
      <a
        key={m.index}
        className="cite"
        href={`#${encodeURIComponent(m[1].trim())}`}
        title={`${m[1].trim()} / ${m[2].trim()}`}
        onClick={(e) => e.preventDefault()}
      >
        {m[1].trim()}
        <span className="cite-sec"> {m[2].trim()}</span>
      </a>
    );
    last = m.index + m[0].length;
  }
  if (last < text.length) parts.push(text.slice(last));
  return parts;
}

function Body({ text }) {
  return text.split(/\n{2,}/).map((para, i) => (
    <p key={i}>
      {para.split("\n").map((line, j) => (
        <span key={j}>
          {j > 0 && <br />}
          {withCitations(line)}
        </span>
      ))}
    </p>
  ));
}

function Message({ m }) {
  const chips = [...new Set((m.trace ?? []).map((t) => CHIP[t] ?? t))];
  return (
    <article className={`msg ${m.role}`}>
      <div className="msg-meta mono">
        {m.role === "user" ? "you" : "fieldnote"}
        {m.agent && <span className="agent">{m.agent}</span>}
      </div>
      <Body text={m.text} />
      {chips.length > 0 && (
        <div className="trace">
          {chips.map((c) => (
            <span key={c} className={`chip ${c}`}>
              {c}
            </span>
          ))}
        </div>
      )}
    </article>
  );
}

export default function ChatPanel({ messages, pending, filed, busy, onSend, onDecide }) {
  const [draft, setDraft] = useState("");
  const end = useRef(null);

  useEffect(() => {
    end.current?.scrollIntoView({ behavior: "smooth", block: "end" });
  }, [messages, pending, busy]);

  const submit = (e) => {
    e.preventDefault();
    if (!draft.trim()) return;
    onSend(draft.trim());
    setDraft("");
  };

  return (
    <section className="chat">
      <div className="thread">
        {messages.length === 0 && (
          <div className="empty">
            <h1>What needs looking at?</h1>
            <p>
              Ask about a lockout procedure, have a machine's recent readings checked, or describe
              a fault and I will draft the work order for you to sign off.
            </p>
            <div className="starters">
              {STARTERS.map((s) => (
                <button key={s} onClick={() => onSend(s)}>
                  {s}
                </button>
              ))}
            </div>
          </div>
        )}
        {messages.map((m, i) => (
          <Message key={i} m={m} />
        ))}
        {busy && (
          <div className="working mono">
            <span /> <span /> <span /> reading manuals and sensor logs
          </div>
        )}
        {filed && (
          <p className="filed mono">
            filed {filed.id} for {filed.asset_id}
          </p>
        )}
        {pending && <WorkOrderTag draft={pending} busy={busy} onDecide={onDecide} />}
        <div ref={end} />
      </div>
      <form className="composer" onSubmit={submit}>
        <input
          value={draft}
          onChange={(e) => setDraft(e.target.value)}
          placeholder="Ask about a manual, a machine, or a fault"
          disabled={busy}
        />
        <button type="submit" disabled={busy || !draft.trim()}>
          Send
        </button>
      </form>
    </section>
  );
}
