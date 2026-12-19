import React, { useState } from "react";
import { api } from "../api.js";

const BLANK = { key: "", name: "", unit: "", lo: 0, hi: 100 };

export default function SensorEditor({ asset, onClose, onSaved }) {
  const [rows, setRows] = useState((asset.sensors || []).map((s) => ({ ...s })));
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const edit = (i, k, v) => setRows((r) => r.map((x, j) => (j === i ? { ...x, [k]: v } : x)));

  async function save() {
    const out = rows.map((r) => ({ ...r, key: r.key.trim(), name: r.name.trim(), unit: r.unit.trim(), lo: Number(r.lo), hi: Number(r.hi) }));
    if (out.some((r) => !r.key || !r.name || isNaN(r.lo) || isNaN(r.hi) || r.lo >= r.hi)) return setError("Each sensor needs a key, a name and a low limit below the high limit.");
    if (new Set(out.map((r) => r.key)).size !== out.length) return setError("Sensor keys must be unique.");
    setBusy(true);
    try {
      await api.setSensors(asset.id, out);
      onSaved();
      onClose();
    } catch (e) {
      setError(e.message);
      setBusy(false);
    }
  }

  return (
    <div className="modal-back">
      <div className="modal" style={{ inset: "10% 12%" }}>
        <div className="modal-head">
          <h2>Sensors · <span className="mono">{asset.id}</span></h2>
          <div className="row gap">
            <button className="btn" onClick={onClose}>Cancel</button>
            <button className="btn primary" onClick={save} disabled={busy}>Save</button>
          </div>
        </div>
        <div className="modal-body">
          <table className="data">
            <thead><tr><th>Key</th><th>Name</th><th>Unit</th><th>Low</th><th>High</th><th /></tr></thead>
            <tbody>
              {rows.map((r, i) => (
                <tr key={i}>
                  <td><input className="mono" value={r.key} onChange={(e) => edit(i, "key", e.target.value)} /></td>
                  <td><input value={r.name} onChange={(e) => edit(i, "name", e.target.value)} /></td>
                  <td><input value={r.unit} onChange={(e) => edit(i, "unit", e.target.value)} style={{ width: 70 }} /></td>
                  <td><input type="number" step="any" value={r.lo} onChange={(e) => edit(i, "lo", e.target.value)} style={{ width: 90 }} /></td>
                  <td><input type="number" step="any" value={r.hi} onChange={(e) => edit(i, "hi", e.target.value)} style={{ width: 90 }} /></td>
                  <td><button className="link" onClick={() => setRows((x) => x.filter((_, j) => j !== i))}>Remove</button></td>
                </tr>
              ))}
              {!rows.length && <tr><td colSpan={6} className="muted">No sensors.</td></tr>}
            </tbody>
          </table>
          <p><button className="btn" onClick={() => setRows((r) => [...r, { ...BLANK }])}>Add sensor</button></p>
          {error && <div className="error-text">{error}</div>}
        </div>
      </div>
    </div>
  );
}
