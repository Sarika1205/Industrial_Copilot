import React, { useEffect, useRef, useState } from "react";
import { api } from "../api.js";
import { useAuth } from "../auth.js";
import WorkOrderForm from "./WorkOrderForm.jsx";

const cap = (s) => (s ? s[0].toUpperCase() + s.slice(1) : "Assistant");

export default function CopilotPanel({ asset, seed }) {
  const { user } = useAuth();
  const [thread] = useState(() => `web-${user.username}-${Date.now().toString(36)}`);
  const [msgs, setMsgs] = useState([]);
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const [useContext, setUseContext] = useState(true);
  const end = useRef(null);

  useEffect(() => {
    if (seed) setInput(seed.text);
  }, [seed]);
  useEffect(() => {
    // scrollIntoView returns a Promise in current browsers; an effect may only return a clean-up function.
    end.current?.scrollIntoView({ block: "end" });
  }, [msgs, busy]);

  const addReply = (res) =>
    setMsgs((m) => [
      ...m,
      { role: "copilot", agent: res.agent, text: res.reply, citations: res.citations || [], trace: res.tool_trace || [], pending: res.pending_ticket, ticket: res.ticket },
    ]);
  const fail = (e) => setMsgs((m) => [...m, { role: "error", text: e.message }]);

  async function send() {
    const text = input.trim();
    if (!text || busy) return;
    const ctx = asset && useContext ? `[Context: asset ${asset.id}, ${asset.name}, ${asset.type}] ` : "";
    setMsgs((m) => [...m, { role: "user", text, ctx: asset && useContext ? asset.id : "" }]);
    setInput("");
    setBusy(true);
    const full = ctx + text;
    const patchLast = (fn) => setMsgs((m) => m.map((x, i) => (i === m.length - 1 ? fn(x) : x)));
    setMsgs((m) => [...m, { role: "copilot", text: "", status: "", streaming: true, citations: [], trace: [] }]);
    try {
      let res;
      try {
        res = await api.chatStream(thread, full, {
          onStatus: (t) => patchLast((x) => ({ ...x, status: t })),
          onToken: (t) => patchLast((x) => ({ ...x, text: x.text + t })),
        });
      } catch (err) {
        if (err.status === 401) throw err;
        patchLast((x) => ({ ...x, text: "", status: "" }));
        res = await api.chat(thread, full);
      }
      setMsgs((m) => m.slice(0, -1));
      addReply(res);
    } catch (e) {
      setMsgs((m) => m.filter((x) => !x.streaming));
      fail(e);
    } finally {
      setBusy(false);
    }
  }

  async function decide(index, approve, edits) {
    setBusy(true);
    setMsgs((m) => m.map((x, i) => (i === index ? { ...x, pending: null } : x)));
    try {
      addReply(await api.decide(thread, approve, approve ? edits : undefined));
    } catch (e) {
      fail(e);
    } finally {
      setBusy(false);
    }
  }

  return (
    <aside className="copilot">
      <div className="copilot-head">
        <strong>Copilot</strong>
        <label className="ctx">
          <input type="checkbox" checked={useContext} onChange={(e) => setUseContext(e.target.checked)} disabled={!asset} />
          <span className="ctx-chip">Context: <span className="mono">{asset ? asset.id : "none"}</span></span>
        </label>
      </div>
      <div className="copilot-log">
        {!msgs.length && <p className="muted pad">Ask about readings, manuals or maintenance procedures. The selected asset is added to each question as context.</p>}
        {msgs.map((m, i) => (
          <div key={i} className={`msg ${m.role}`}>
            <div className="msg-label">
              {m.role === "user" ? `${user.name}${m.ctx ? ` · ${m.ctx}` : ""}` : m.role === "error" ? "System" : `Copilot · ${cap(m.agent)}`}
            </div>
            {m.streaming && m.status && <div className="muted small">{m.status}</div>}
            <div className="msg-text">{m.text}</div>
            {m.citations?.length > 0 && <div className="cites">{m.citations.map((c, k) => <span key={k} className="cite">{c}</span>)}</div>}
            {m.trace?.length > 0 && <div className="trace">{m.trace.join(" > ")}</div>}
            {m.ticket && <div className="notice">Work order <span className="mono">{m.ticket.id}</span> {m.ticket.status || "submitted"}.</div>}
            {m.pending && (
              <WorkOrderForm
                ticket={m.pending}
                assetId={asset?.id}
                busy={busy}
                onSubmit={(edits) => decide(i, true, edits)}
                onDiscard={() => decide(i, false)}
              />
            )}
          </div>
        ))}
        {busy && !msgs.some((x) => x.streaming) && <div className="muted small pad">Working...</div>}
        <div ref={end} />
      </div>
      <form className="copilot-input" onSubmit={(e) => { e.preventDefault(); send(); }}>
        <textarea
          rows={3}
          value={input}
          placeholder="Ask a question"
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); send(); } }}
        />
        <button className="btn primary" disabled={busy || !input.trim()}>Send</button>
      </form>
    </aside>
  );
}
