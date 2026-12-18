import { useEffect, useMemo, useState } from "react";
import {
  CartesianGrid,
  Line,
  LineChart,
  ReferenceArea,
  ResponsiveContainer,
  Scatter,
  ComposedChart,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { getTelemetry } from "../api.js";

const SIGNALS = [
  { key: "temperature_c", label: "Temperature", unit: "C", color: "#F7768E" },
  { key: "pressure_bar", label: "Pressure", unit: "bar", color: "#7AA2F7" },
  { key: "vibration_mm_s", label: "Vibration", unit: "mm/s", color: "#4FD1C5" },
];
const WINDOWS = [
  { n: 96, label: "8 h" },
  { n: 288, label: "24 h" },
  { n: 576, label: "48 h" },
];

function normalBand(rows, key) {
  const vals = rows.filter((r) => !r.flag).map((r) => r[key]).sort((a, b) => a - b);
  if (vals.length < 3) return null;
  const mid = vals[Math.floor(vals.length / 2)];
  const mean = vals.reduce((s, v) => s + v, 0) / vals.length;
  const sd = Math.sqrt(vals.reduce((s, v) => s + (v - mean) ** 2, 0) / vals.length);
  return [mid - 2 * sd, mid + 2 * sd];
}

function Diamond({ cx, cy }) {
  if (cx == null || cy == null) return null;
  return (
    <path
      d={`M${cx},${cy - 6} L${cx + 6},${cy} L${cx},${cy + 6} L${cx - 6},${cy} Z`}
      fill="#A78BFA"
      stroke="#DCE7F3"
      strokeWidth="1"
    />
  );
}

function SignalChart({ rows, signal }) {
  const band = useMemo(() => normalBand(rows, signal.key), [rows, signal.key]);
  const flagged = useMemo(() => rows.filter((r) => r.flag), [rows]);
  return (
    <div className="signal">
      <div className="signal-title">
        {signal.label} <span className="mono muted">{signal.unit}</span>
      </div>
      <ResponsiveContainer width="100%" height={150}>
        <ComposedChart data={rows} margin={{ top: 6, right: 8, bottom: 0, left: -18 }}>
          <CartesianGrid stroke="#22314D" strokeDasharray="2 4" vertical={false} />
          <XAxis dataKey="t" hide />
          <YAxis
            domain={["auto", "auto"]}
            tick={{ fill: "#7C8BA1", fontSize: 10, fontFamily: "IBM Plex Mono" }}
            tickFormatter={(v) => Number(v).toFixed(0)}
            axisLine={false}
            tickLine={false}
          />
          {band && <ReferenceArea y1={band[0]} y2={band[1]} fill={signal.color} fillOpacity={0.09} />}
          <Tooltip
            contentStyle={{
              background: "#17233A",
              border: "1px solid #22314D",
              borderRadius: 8,
              fontFamily: "IBM Plex Mono",
              fontSize: 12,
            }}
            labelFormatter={(t) => new Date(t).toLocaleString()}
            formatter={(v) => [`${Number(v).toFixed(2)} ${signal.unit}`, signal.label]}
          />
          <Line
            type="monotone"
            dataKey={signal.key}
            stroke={signal.color}
            strokeWidth={1.6}
            dot={false}
            isAnimationActive={false}
          />
          <Scatter data={flagged} dataKey={signal.key} shape={<Diamond />} isAnimationActive={false} />
        </ComposedChart>
      </ResponsiveContainer>
    </div>
  );
}

export default function InstrumentPanel({ assetId, assets }) {
  const [n, setN] = useState(288);
  const [rows, setRows] = useState([]);
  const [error, setError] = useState(null);
  const asset = assets.find((a) => a.id === assetId);

  useEffect(() => {
    if (!assetId) return undefined;
    let live = true;
    setError(null);
    getTelemetry(assetId, n)
      .then((data) => live && setRows(data.map((r) => ({ ...r, t: new Date(r.ts).getTime() }))))
      .catch((e) => live && setError(e.message));
    return () => {
      live = false;
    };
  }, [assetId, n, asset?.status]);

  const last = rows[rows.length - 1];
  const flagCount = rows.filter((r) => r.flag).length;

  return (
    <section className="panel">
      <div className="panel-head">
        <h2 className="label mono">
          Instrument panel {assetId && <span className="sep">/</span>} {assetId}
        </h2>
        <div className="seg">
          {WINDOWS.map((w) => (
            <button key={w.n} className={n === w.n ? "on" : ""} onClick={() => setN(w.n)}>
              {w.label}
            </button>
          ))}
        </div>
      </div>
      {error && <p className="warn">No telemetry ({error})</p>}
      {last && (
        <div className="readouts">
          {SIGNALS.map((s) => (
            <div key={s.key} className={`readout ${last.flag ? "hot" : ""}`}>
              <span className="k">{s.label}</span>
              <span className="v mono">
                {Number(last[s.key]).toFixed(1)}
                <span className="u">{s.unit}</span>
              </span>
            </div>
          ))}
        </div>
      )}
      {rows.length > 0 && SIGNALS.map((s) => <SignalChart key={s.key} rows={rows} signal={s} />)}
      {rows.length > 0 && (
        <p className="foot mono">
          {flagCount} of {rows.length} readings flagged / shaded band is median +/- 2 sigma of
          unflagged data
        </p>
      )}
    </section>
  );
}
