import React, { useEffect, useMemo, useState } from "react";
import { ComposedChart, Line, ReferenceArea, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis, Brush } from "recharts";
import { api } from "../api.js";
import { ChartLegend, COLORS, SIGNALS, SignalPlot, fmtTick, toRows } from "./SignalChart.jsx";

const RANGES = [["1h", 12], ["24h", 288], ["7d", 2016], ["14d", 4032]];
const OVERLAY_COLORS = ["#1F5FA8", "#0E8C8C", "#6B4E9B"];

function csv(assetId, data) {
  const head = "timestamp,temperature_c,pressure_bar,vibration_mm_s,score,flag";
  const lines = data.map((d) => [d.ts, d.temperature_c, d.pressure_bar, d.vibration_mm_s, d.score, d.flag].join(","));
  const url = URL.createObjectURL(new Blob([[head, ...lines].join("\n")], { type: "text/csv" }));
  const a = document.createElement("a");
  a.href = url;
  a.download = `${assetId}-telemetry.csv`;
  a.click();
  URL.revokeObjectURL(url);
}

export default function ChartModal({ assetId, sig, bands, onClose, onAsk }) {
  const [n, setN] = useState(288);
  const [data, setData] = useState([]);
  const [overlay, setOverlay] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    setError("");
    api.telemetry(assetId, n).then(setData).catch((e) => setError(e.message));
  }, [assetId, n]);

  useEffect(() => {
    const onKey = (e) => e.key === "Escape" && onClose();
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [onClose]);

  const rows = useMemo(() => toRows(data, sig.key), [data, sig]);
  const norm = useMemo(
    () =>
      data.map((d) => {
        const r = { t: new Date(d.ts).getTime() };
        SIGNALS.forEach((s) => {
          const [lo, hi] = bands[s.key];
          r[s.key] = (d[s.key] - lo) / (hi - lo);
        });
        return r;
      }),
    [data, bands]
  );
  const span = rows.length ? rows[rows.length - 1].t - rows[0].t : 0;
  const flagged = data.filter((d) => d.flag).length;

  return (
    <div className="modal-back">
      <div className="modal">
        <div className="modal-head">
          <h2>{assetId} · {sig.label} <span className="muted">({sig.unit})</span></h2>
          <div className="row gap">
            <div className="seg">
              {RANGES.map(([label, v]) => (
                <button key={label} className={n === v ? "active" : ""} onClick={() => setN(v)}>{label}</button>
              ))}
            </div>
            <label className="check"><input type="checkbox" checked={overlay} onChange={(e) => setOverlay(e.target.checked)} />Overlay other signals (normalised)</label>
            <button className="btn" onClick={() => csv(assetId, data)} disabled={!data.length}>Export CSV</button>
            <button className="btn" onClick={() => onAsk(`Why is ${assetId} ${sig.short} out of range?`)}>Ask Copilot</button>
            <button className="btn" onClick={onClose}>Close</button>
          </div>
        </div>
        <div className="modal-body">
          {error && <div className="error-text">{error}</div>}
          {!overlay && rows.length > 0 && <SignalPlot sig={sig} rows={rows} band={bands[sig.key]} height={Math.max(360, window.innerHeight - 260)} brush />}
          {overlay && (
            <ResponsiveContainer width="100%" height={Math.max(360, window.innerHeight - 260)}>
              <ComposedChart data={norm} margin={{ top: 8, right: 16, bottom: 0, left: 0 }}>
                <XAxis dataKey="t" type="number" scale="time" domain={["dataMin", "dataMax"]} tickFormatter={(t) => fmtTick(t, span)} tick={{ fontSize: 11, fill: COLORS.muted }} minTickGap={40} />
                <YAxis tick={{ fontSize: 11, fill: COLORS.muted }} width={40} tickFormatter={(v) => v.toFixed(1)} />
                <ReferenceArea y1={0} y2={1} fill={COLORS.band} fillOpacity={0.14} stroke={COLORS.band} strokeOpacity={0.4} />
                <ReferenceLine y={1.15} stroke={COLORS.alarm} strokeDasharray="5 3" />
                <Tooltip
                  isAnimationActive={false}
                  labelFormatter={(t) => new Date(t).toLocaleString()}
                  formatter={(v, name) => [v.toFixed(2), name]}
                />
                {SIGNALS.map((s, i) => (
                  <Line key={s.key} name={`${s.label} (0 = low limit, 1 = high limit)`} dataKey={s.key} stroke={OVERLAY_COLORS[i]} strokeWidth={s.key === sig.key ? 2 : 1.2} dot={false} isAnimationActive={false} />
                ))}
                <Brush dataKey="t" height={26} stroke={COLORS.line} tickFormatter={(t) => fmtTick(t, span)} travellerWidth={8} />
              </ComposedChart>
            </ResponsiveContainer>
          )}
          <ChartLegend overlay={overlay} />
          {overlay && (
            <div className="legend">
              {SIGNALS.map((s, i) => (
                <span key={s.key}><i className="sw" style={{ background: OVERLAY_COLORS[i] }} />{s.label}</span>
              ))}
              <span className="muted">Values scaled so the normal range spans 0 to 1.</span>
            </div>
          )}
          <div className="muted small">{data.length} samples · {flagged} flagged by model. Drag the handles under the chart to zoom.</div>
        </div>
      </div>
    </div>
  );
}
