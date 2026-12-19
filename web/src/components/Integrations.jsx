import React, { useCallback, useEffect, useState } from "react";
import { api, fmtDate } from "../api.js";

const KINDS = ["simulator", "mqtt", "opcua", "http"];
const FIELDS = {
  mqtt: [["host", "Host", "text"], ["port", "Port", "number"], ["topic_prefix", "Topic prefix", "text"]],
  opcua: [["endpoint", "Endpoint", "text"], ["interval_s", "Interval (s)", "number"]],
  http: [],
  simulator: [],
};
const EMPTY = { name: "", kind: "simulator", config: {}, mapping: [] };
const EXAMPLE = `{
  "readings": [
    { "tag": "boiler.temp", "value": 82.4, "ts": "2026-01-01T08:00:00Z" }
  ]
}`;

export default function Integrations({ assets }) {
  const [list, setList] = useState([]);
  const [form, setForm] = useState(EMPTY);
  const [msgs, setMsgs] = useState({});
  const [error, setError] = useState("");

  const load = useCallback(() => api.integrations().then(setList).catch((e) => setError(e.message)), []);
  useEffect(() => { load(); }, [load]);

  const run = (fn) => async () => {
    try { await fn(); await load(); } catch (e) { setError(e.message); }
  };
  const test = (i) => async () => {
    try {
      const r = await api.testIntegration(i.id);
      setMsgs((m) => ({ ...m, [i.id]: r.message || (r.ok ? "OK" : "Failed") }));
    } catch (e) {
      setMsgs((m) => ({ ...m, [i.id]: e.message }));
    }
  };

  const setConfig = (k, type) => (e) =>
    setForm((f) => ({ ...f, config: { ...f.config, [k]: type === "number" ? Number(e.target.value) : e.target.value } }));
  const setMap = (i, patch) => setForm((f) => ({ ...f, mapping: f.mapping.map((m, j) => (j === i ? { ...m, ...patch } : m)) }));
  const sensorsOf = (id) => assets.find((a) => a.id === id)?.sensors || [];

  async function add(e) {
    e.preventDefault();
    setError("");
    try {
      await api.addIntegration({ ...form, enabled: true });
      setForm(EMPTY);
      load();
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <div className="page">
      <div className="page-head"><h1>Integrations</h1></div>
      {error && <div className="error-text">{error}</div>}
      <section className="panel">
        <table className="data">
          <thead><tr><th>Name</th><th>Kind</th><th>Status</th><th>Last seen</th><th>Enabled</th><th /></tr></thead>
          <tbody>
            {list.map((i) => (
              <tr key={i.id}>
                <td>{i.name}</td>
                <td className="mono">{i.kind}</td>
                <td>{i.status}{msgs[i.id] && <div className="muted small">{msgs[i.id]}</div>}</td>
                <td>{fmtDate(i.last_seen) || "-"}</td>
                <td><input type="checkbox" checked={!!i.enabled} onChange={run(() => api.setIntegration(i.id, { ...i, enabled: !i.enabled }))} /></td>
                <td className="num">
                  <span className="row gap">
                    <button className="link" onClick={test(i)}>Test</button>
                    <button className="link" onClick={run(() => window.confirm(`Delete ${i.name}?`) && api.deleteIntegration(i.id))}>Delete</button>
                  </span>
                </td>
              </tr>
            ))}
            {!list.length && <tr><td colSpan={6} className="muted">No integrations.</td></tr>}
          </tbody>
        </table>
      </section>
      <form className="panel pad form-stack" onSubmit={add} style={{ marginTop: 16 }}>
        <h3>New integration</h3>
        <label className="field"><span>Name</span><input value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} required /></label>
        <label className="field"><span>Kind</span>
          <select value={form.kind} onChange={(e) => setForm({ ...form, kind: e.target.value, config: {} })}>
            {KINDS.map((k) => <option key={k}>{k}</option>)}
          </select>
        </label>
        {FIELDS[form.kind].map(([k, label, type]) => (
          <label className="field" key={k}><span>{label}</span><input type={type} value={form.config[k] ?? ""} onChange={setConfig(k, type)} required /></label>
        ))}
        {form.kind === "http" && (
          <div className="field">
            <span>Push readings to <span className="mono">POST /api/ingest</span> with header <span className="mono">X-Ingest-Key</span></span>
            <pre className="mono small">{EXAMPLE}</pre>
          </div>
        )}
        <h3>Mapping</h3>
        <table className="data">
          <thead><tr><th>Tag</th><th>Asset</th><th>Sensor</th><th /></tr></thead>
          <tbody>
            {form.mapping.map((m, i) => (
              <tr key={i}>
                <td><input className="mono" value={m.tag} onChange={(e) => setMap(i, { tag: e.target.value })} required /></td>
                <td>
                  <select value={m.asset} onChange={(e) => setMap(i, { asset: e.target.value, sensor: "" })} required>
                    <option value="">Select</option>
                    {assets.map((a) => <option key={a.id} value={a.id}>{a.id}</option>)}
                  </select>
                </td>
                <td>
                  <select value={m.sensor} onChange={(e) => setMap(i, { sensor: e.target.value })} required>
                    <option value="">Select</option>
                    {sensorsOf(m.asset).map((s) => <option key={s.key} value={s.key}>{s.name}</option>)}
                  </select>
                </td>
                <td><button type="button" className="link" onClick={() => setForm((f) => ({ ...f, mapping: f.mapping.filter((_, j) => j !== i) }))}>Remove</button></td>
              </tr>
            ))}
            {!form.mapping.length && <tr><td colSpan={4} className="muted">No mappings.</td></tr>}
          </tbody>
        </table>
        <p><button type="button" className="btn" onClick={() => setForm((f) => ({ ...f, mapping: [...f.mapping, { tag: "", asset: "", sensor: "" }] }))}>Add mapping</button></p>
        <button className="btn primary">Create integration</button>
      </form>
    </div>
  );
}
