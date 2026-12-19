import React from "react";
import { Brush, ComposedChart, Line, ReferenceArea, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

export const COLORS = { line: "#1F5FA8", band: "#0E8C8C", alarm: "#C62828", muted: "#5B6B7D", grid: "#E6EAEE" };

export const SIGNALS = [
  { key: "temperature_c", label: "Temperature", unit: "°C", short: "temperature" },
  { key: "pressure_bar", label: "Pressure", unit: "bar", short: "pressure" },
  { key: "vibration_mm_s", label: "Vibration", unit: "mm/s", short: "vibration" },
];

export const alarmLimit = (band) => band[1] * 1.15;
export const toRows = (data, key) => data.map((d) => ({ t: new Date(d.ts).getTime(), v: d[key], f: d.flag ? d[key] : null, flag: d.flag }));
export const fmtTick = (t, span) => {
  const d = new Date(t);
  return span > 2 * 86400000
    ? d.toLocaleDateString([], { month: "short", day: "numeric" })
    : d.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
};

function FlagDot({ cx, cy, value }) {
  if (value == null || cx == null) return null;
  return <polygon points={`${cx},${cy - 5} ${cx + 5},${cy} ${cx},${cy + 5} ${cx - 5},${cy}`} fill={COLORS.alarm} stroke="#fff" strokeWidth="1" />;
}

export function ChartLegend({ overlay }) {
  return (
    <div className="legend">
      {!overlay && <span><i className="sw line" />Reading</span>}
      <span><i className="sw band" />Normal range</span>
      <span><i className="sw alarm" />Alarm limit</span>
      {!overlay && <span><i className="sw flag" />Flagged by model</span>}
    </div>
  );
}

function SignalTooltip({ active, payload, sig, band }) {
  if (!active || !payload?.length) return null;
  const r = payload[0].payload;
  let note = "";
  if (r.flag) {
    note = r.v > band[1] ? `${(r.v - band[1]).toFixed(2)} ${sig.unit} above normal` : r.v < band[0] ? `${(band[0] - r.v).toFixed(2)} ${sig.unit} below normal` : "Flagged by model";
  }
  return (
    <div className="tip">
      <div className="muted">{new Date(r.t).toLocaleString()}</div>
      <div className="mono strong">{r.v.toFixed(2)} {sig.unit}</div>
      {note && <div className="alarm-text">{note}</div>}
    </div>
  );
}

export function SignalPlot({ sig, rows, band, height = 190, brush = false }) {
  const alarm = alarmLimit(band);
  const vals = rows.map((r) => r.v);
  const pad = (alarm - band[0]) * 0.08;
  const lo = Math.min(band[0], ...vals) - pad;
  const hi = Math.max(alarm, ...vals) + pad;
  const span = rows.length ? rows[rows.length - 1].t - rows[0].t : 0;
  return (
    <ResponsiveContainer width="100%" height={height}>
      <ComposedChart data={rows} margin={{ top: 8, right: 12, bottom: 0, left: 0 }}>
        <XAxis dataKey="t" type="number" scale="time" domain={["dataMin", "dataMax"]} tickFormatter={(t) => fmtTick(t, span)} tick={{ fontSize: 11, fill: COLORS.muted }} stroke="#C5CCD4" minTickGap={40} />
        <YAxis domain={[lo, hi]} tickFormatter={(v) => v.toFixed(0)} tick={{ fontSize: 11, fill: COLORS.muted }} stroke="#C5CCD4" width={40} />
        <ReferenceArea y1={band[0]} y2={band[1]} fill={COLORS.band} fillOpacity={0.14} stroke={COLORS.band} strokeOpacity={0.4} />
        <ReferenceLine y={alarm} stroke={COLORS.alarm} strokeDasharray="5 3" />
        <Tooltip content={<SignalTooltip sig={sig} band={band} />} isAnimationActive={false} />
        <Line dataKey="v" stroke={COLORS.line} strokeWidth={1.5} dot={false} isAnimationActive={false} activeDot={{ r: 3 }} />
        <Line dataKey="f" stroke="none" dot={<FlagDot />} activeDot={false} isAnimationActive={false} legendType="none" />
        {brush && <Brush dataKey="t" height={26} stroke={COLORS.line} tickFormatter={(t) => fmtTick(t, span)} travellerWidth={8} />}
      </ComposedChart>
    </ResponsiveContainer>
  );
}

export default function SignalChart({ sig, data, band, assetId, onOpen, onAsk }) {
  const rows = toRows(data, sig.key);
  return (
    <section className="panel chart-panel">
      <div className="panel-head">
        <h3>{sig.label} <span className="muted">({sig.unit})</span></h3>
        <span className="row gap">
          <button className="link" onClick={onOpen}>Expand</button>
          <button className="link" onClick={() => onAsk(`Why is ${assetId} ${sig.short} out of range?`)}>Ask Copilot</button>
        </span>
      </div>
      <div className="chart-click" onClick={onOpen} title="Click to enlarge">
        {rows.length ? <SignalPlot sig={sig} rows={rows} band={band} /> : <div className="empty">No telemetry.</div>}
      </div>
      <ChartLegend />
    </section>
  );
}
