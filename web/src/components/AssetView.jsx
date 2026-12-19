import React, { useEffect, useState } from "react";
import { api } from "../api.js";
import { StatusChip } from "./AssetSidebar.jsx";
import ChartModal from "./ChartModal.jsx";
import SignalChart, { SIGNALS } from "./SignalChart.jsx";

export default function AssetView({ asset, onAsk }) {
  const [data, setData] = useState([]);
  const [bands, setBands] = useState(null);
  const [error, setError] = useState("");
  const [open, setOpen] = useState(null);

  useEffect(() => {
    let alive = true;
    setData([]);
    setBands(null);
    setError("");
    api.bands(asset.id).then((b) => alive && setBands(b)).catch((e) => alive && setError(e.message));
    const load = () => api.telemetry(asset.id, 288).then((d) => alive && setData(d)).catch((e) => alive && setError(e.message));
    load();
    const t = setInterval(load, 30000);
    return () => {
      alive = false;
      clearInterval(t);
    };
  }, [asset.id]);

  const last = data[data.length - 1];
  const flagged = data.filter((d) => d.flag);

  return (
    <div className="page">
      <div className="page-head">
        <div>
          <h1><span className="mono">{asset.id}</span> <span className="light">{asset.name}</span></h1>
          <div className="muted">{asset.type}</div>
        </div>
        <StatusChip status={asset.status} />
      </div>
      {error && <div className="error-text">{error}</div>}
      {bands && (
        <>
          <div className="kpis">
            {SIGNALS.map((s) => {
              const [lo, hi] = bands[s.key];
              const v = last?.[s.key];
              const out = v != null && (v > hi || v < lo);
              return (
                <div className="kpi panel" key={s.key}>
                  <div className="kpi-label">{s.label}</div>
                  <div className={`kpi-value mono ${out ? "alarm-text" : ""}`}>{v != null ? v.toFixed(1) : "-"}<small>{s.unit}</small></div>
                  <div className="muted small">Normal <span className="mono">{lo} to {hi} {s.unit}</span></div>
                </div>
              );
            })}
            <div className="kpi panel">
              <div className="kpi-label">Flagged, last 24 h</div>
              <div className={`kpi-value mono ${flagged.length ? "alarm-text" : ""}`}>{flagged.length}<small>samples</small></div>
              <div className="muted small">of <span className="mono">{data.length}</span> readings</div>
            </div>
          </div>
          <div className="charts">
            {SIGNALS.map((s) => (
              <SignalChart key={s.key} sig={s} data={data} band={bands[s.key]} assetId={asset.id} onOpen={() => setOpen(s)} onAsk={onAsk} />
            ))}
          </div>
          <section className="panel">
            <div className="panel-head"><h3>Recent flagged readings</h3></div>
            <table className="data">
              <thead><tr><th>Time</th>{SIGNALS.map((s) => <th key={s.key} className="num">{s.label} ({s.unit})</th>)}<th className="num">Score</th><th /></tr></thead>
              <tbody>
                {flagged.slice(-5).reverse().map((d) => (
                  <tr key={d.ts}>
                    <td className="mono">{new Date(d.ts).toLocaleString()}</td>
                    {SIGNALS.map((s) => <td key={s.key} className="num mono">{d[s.key].toFixed(2)}</td>)}
                    <td className="num mono">{d.score?.toFixed(2)}</td>
                    <td className="num"><button className="link" onClick={() => onAsk(`Why was ${asset.id} flagged at ${new Date(d.ts).toLocaleString()}?`)}>Ask Copilot</button></td>
                  </tr>
                ))}
                {!flagged.length && <tr><td colSpan={6} className="muted">No flagged readings in the last 24 hours.</td></tr>}
              </tbody>
            </table>
          </section>
        </>
      )}
      {open && <ChartModal assetId={asset.id} sig={open} bands={bands} onClose={() => setOpen(null)} onAsk={(t) => { setOpen(null); onAsk(t); }} />}
    </div>
  );
}
