import React, { useState } from "react";
import { api } from "../api.js";
import { useAuth } from "../auth.js";

const LABELS = { ok: "OK", watch: "Watch", alarm: "Alarm", no_data: "No data" };

export function StatusChip({ status }) {
  return (
    <span className={`chip ${status}`}>
      <i />
      {LABELS[status] || status}
    </span>
  );
}

export default function AssetSidebar({ assets, selected, onSelect, onAdded }) {
  const { user } = useAuth();
  const [q, setQ] = useState("");
  const [adding, setAdding] = useState(false);
  const [form, setForm] = useState({ id: "", name: "", type: "" });
  const [error, setError] = useState("");

  const list = assets.filter((a) => `${a.id} ${a.name} ${a.type}`.toLowerCase().includes(q.toLowerCase()));
  const set = (k) => (e) => setForm({ ...form, [k]: e.target.value });

  async function add(e) {
    e.preventDefault();
    setError("");
    try {
      await api.addAsset(form);
      setForm({ id: "", name: "", type: "" });
      setAdding(false);
      onAdded(form.id);
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <aside className="sidebar">
      <div className="sidebar-head">
        <input placeholder="Filter assets" value={q} onChange={(e) => setQ(e.target.value)} />
        {user.role === "admin" && (
          <button className="btn" onClick={() => setAdding(!adding)}>{adding ? "Cancel" : "Add asset"}</button>
        )}
      </div>
      {adding && (
        <form className="sidebar-form" onSubmit={add}>
          <input placeholder="ID (e.g. PRS-08)" value={form.id} onChange={set("id")} required />
          <input placeholder="Name" value={form.name} onChange={set("name")} required />
          <input placeholder="Type" value={form.type} onChange={set("type")} required />
          {error && <div className="error-text">{error}</div>}
          <button className="btn primary">Create asset</button>
        </form>
      )}
      <ul className="asset-list">
        {list.map((a) => (
          <li key={a.id}>
            <button className={a.id === selected ? "active" : ""} onClick={() => onSelect(a.id)}>
              <span className="row between">
                <span className="mono strong">{a.id}</span>
                <StatusChip status={a.status} />
              </span>
              <span className="muted small">{a.name} · {a.type}</span>
            </button>
          </li>
        ))}
        {!list.length && <li className="muted pad">No assets found.</li>}
      </ul>
    </aside>
  );
}
