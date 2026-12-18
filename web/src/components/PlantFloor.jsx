import { useEffect, useState } from "react";
import { getTelemetry } from "../api.js";

const STATE_LABEL = { ok: "nominal", watch: "watch", alarm: "alarm" };
const STATE_COLOR = { ok: "#4FD1C5", watch: "#F6C177", alarm: "#F7768E" };

function Spark({ values, color }) {
  if (values.length < 2) return <svg className="spark" />;
  const lo = Math.min(...values);
  const span = Math.max(...values) - lo || 1;
  const step = 200 / (values.length - 1);
  const pts = values
    .map((v, i) => `${(i * step).toFixed(1)},${(20 - ((v - lo) / span) * 18).toFixed(1)}`)
    .join(" ");
  return (
    <svg className="spark" viewBox="0 0 200 22" preserveAspectRatio="none">
      <polyline points={pts} fill="none" stroke={color} strokeWidth="1.4" strokeLinejoin="round" />
    </svg>
  );
}

function AssetCard({ asset, selected, onSelect }) {
  const [series, setSeries] = useState([]);

  useEffect(() => {
    let live = true;
    getTelemetry(asset.id, 48)
      .then((rows) => live && setSeries(rows.map((r) => r.temperature_c)))
      .catch(() => live && setSeries([]));
    return () => {
      live = false;
    };
  }, [asset.id, asset.status]);

  return (
    <button className={`asset ${selected ? "sel" : ""}`} onClick={() => onSelect(asset.id)}>
      <span className="asset-head">
        <span className={`dot ${asset.status}`} />
        <span className="mono asset-id">{asset.id}</span>
        <span className="mono asset-state">{STATE_LABEL[asset.status] ?? asset.status}</span>
      </span>
      <span className="asset-name">{asset.name}</span>
      <Spark values={series} color={STATE_COLOR[asset.status] ?? STATE_COLOR.ok} />
    </button>
  );
}

export default function PlantFloor({ assets, selected, onSelect, threadId, onReset }) {
  return (
    <aside className="rail">
      <div className="brand">
        <span className="mark" />
        <span className="brand-name">Fieldnote</span>
      </div>
      <p className="brand-sub mono">on-prem maintenance copilot</p>
      <h2 className="label mono">Plant floor</h2>
      <div className="assets">
        {assets.map((a) => (
          <AssetCard key={a.id} asset={a} selected={a.id === selected} onSelect={onSelect} />
        ))}
      </div>
      <div className="rail-foot">
        <span className="mono muted">thread {threadId.slice(0, 10)}</span>
        <button className="ghost" onClick={onReset}>
          new thread
        </button>
      </div>
    </aside>
  );
}
