import React, { useCallback, useEffect, useRef, useState } from "react";
import { api, fmtDate } from "../api.js";

export default function Library({ assets }) {
  const [manuals, setManuals] = useState([]);
  const [assetId, setAssetId] = useState("");
  const [drag, setDrag] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const input = useRef(null);

  const load = useCallback(() => api.manuals().then(setManuals).catch((e) => setError(e.message)), []);
  useEffect(() => { load(); }, [load]);
  const indexing = manuals.some((m) => m.status === "indexing");
  useEffect(() => {
    if (!indexing) return;
    const t = setInterval(load, 3000);
    return () => clearInterval(t);
  }, [indexing, load]);

  async function upload(files) {
    setBusy(true);
    setError("");
    for (const f of files) {
      if (!/\.(pdf|md|txt)$/i.test(f.name)) {
        setError(`${f.name}: only pdf, md and txt files are accepted.`);
        continue;
      }
      try {
        await api.uploadManual(f, assetId);
      } catch (e) {
        setError(`${f.name}: ${e.message}`);
      }
    }
    setBusy(false);
    load();
  }

  async function remove(name) {
    if (!window.confirm(`Delete ${name}?`)) return;
    try {
      await api.deleteManual(name);
      load();
    } catch (e) {
      setError(e.message);
    }
  }

  return (
    <div className="page">
      <div className="page-head"><h1>Library</h1></div>
      <section className="panel pad">
        <div className="row gap wrap">
          <label className="inline">Asset
            <select value={assetId} onChange={(e) => setAssetId(e.target.value)}>
              <option value="">All assets</option>
              {assets.map((a) => <option key={a.id} value={a.id}>{a.id} - {a.name}</option>)}
            </select>
          </label>
        </div>
        <div
          className={`dropzone ${drag ? "over" : ""}`}
          onClick={() => input.current.click()}
          onDragOver={(e) => { e.preventDefault(); setDrag(true); }}
          onDragLeave={() => setDrag(false)}
          onDrop={(e) => { e.preventDefault(); setDrag(false); upload([...e.dataTransfer.files]); }}
        >
          {busy ? "Uploading..." : "Drop manuals here or click to browse (pdf, md, txt)"}
          <input ref={input} type="file" multiple accept=".pdf,.md,.txt" hidden onChange={(e) => { upload([...e.target.files]); e.target.value = ""; }} />
        </div>
        {error && <div className="error-text">{error}</div>}
      </section>
      <section className="panel">
        <table className="data">
          <thead><tr><th>Name</th><th>Asset</th><th className="num">Chunks</th><th>Status</th><th>Uploaded</th><th /></tr></thead>
          <tbody>
            {manuals.map((m) => (
              <tr key={m.name}>
                <td>{m.name}</td>
                <td className="mono">{m.asset_id || "All"}</td>
                <td className="num mono">{m.chunks}</td>
                <td><span className={`st st-${m.status}`}>{m.status}</span></td>
                <td className="mono">{fmtDate(m.uploaded_at)}</td>
                <td className="num"><button className="link danger-text" onClick={() => remove(m.name)}>Delete</button></td>
              </tr>
            ))}
            {!manuals.length && <tr><td colSpan={6} className="muted">No manuals uploaded.</td></tr>}
          </tbody>
        </table>
      </section>
    </div>
  );
}
