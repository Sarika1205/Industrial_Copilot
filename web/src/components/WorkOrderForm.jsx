import React, { useState } from "react";

const PRIORITIES = ["low", "medium", "high", "critical"];

export default function WorkOrderForm({ ticket, assetId, busy, onSubmit, onDiscard }) {
  const [f, setF] = useState({
    title: ticket.title || "",
    priority: ticket.priority || "medium",
    loto_required: !!ticket.loto_required,
    description: ticket.description || "",
  });
  const set = (k, v) => setF({ ...f, [k]: v });
  const options = PRIORITIES.includes(f.priority) ? PRIORITIES : [f.priority, ...PRIORITIES];
  const evidence = Array.isArray(ticket.evidence) ? ticket.evidence : ticket.evidence ? [ticket.evidence] : [];

  return (
    <div className="wo-form">
      <div className="wo-title">
        <span>Work order</span>
        <span className="mono muted">ID pending</span>
      </div>
      <div className="wo-grid">
        <label>Asset<input value={ticket.asset_id || assetId || ""} readOnly className="mono" /></label>
        <label>Priority
          <select value={f.priority} onChange={(e) => set("priority", e.target.value)}>
            {options.map((p) => <option key={p}>{p}</option>)}
          </select>
        </label>
      </div>
      <label>Title<input value={f.title} onChange={(e) => set("title", e.target.value)} /></label>
      <label className="check">
        <input type="checkbox" checked={f.loto_required} onChange={(e) => set("loto_required", e.target.checked)} />
        LOTO required {f.loto_required && <span className="loto">LOTO</span>}
      </label>
      <label>Description<textarea rows={4} value={f.description} onChange={(e) => set("description", e.target.value)} /></label>
      {evidence.length > 0 && (
        <div>
          <div className="wo-label">Evidence</div>
          <ul className="evidence">{evidence.map((e, i) => <li key={i}>{typeof e === "string" ? e : JSON.stringify(e)}</li>)}</ul>
        </div>
      )}
      <div className="row gap">
        <button className="btn primary" disabled={busy || !f.title.trim()} onClick={() => onSubmit(f)}>Submit</button>
        <button className="btn" disabled={busy} onClick={onDiscard}>Discard</button>
      </div>
    </div>
  );
}
