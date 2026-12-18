import { useEffect, useState } from "react";
import { getLatestEval, getTickets } from "../api.js";

function EvalStrip({ result }) {
  const entries = Object.entries(result.summary ?? result).filter(([, v]) => typeof v === "number");
  if (entries.length === 0) return null;
  return (
    <div className="evalstrip">
      <h2 className="label mono">Latest eval run</h2>
      <div className="evals">
        {entries.map(([k, v]) => (
          <div key={k} className="readout">
            <span className="k">{k.replace(/_/g, " ")}</span>
            <span className="v mono">{Number.isInteger(v) ? v : v.toFixed(2)}</span>
          </div>
        ))}
      </div>
    </div>
  );
}

export default function TicketLog({ refreshKey }) {
  const [rows, setRows] = useState(null);
  const [error, setError] = useState(null);
  const [evalResult, setEvalResult] = useState(null);

  useEffect(() => {
    getTickets()
      .then(setRows)
      .catch((e) => setError(e.message));
    getLatestEval()
      .then(setEvalResult)
      .catch(() => setEvalResult(null));
  }, [refreshKey]);

  if (error) return <p className="warn pad">Could not load work orders ({error})</p>;
  if (!rows) return <p className="muted pad">Loading</p>;

  return (
    <section className="log">
      {evalResult && <EvalStrip result={evalResult} />}
      {rows.length === 0 ? (
        <p className="muted">No work orders filed yet. Approved drafts land here.</p>
      ) : (
        rows.map((t) => (
          <div key={t.id} className="wo-row">
            <span className="mono id">{t.id}</span>
            <span className="mono">{t.asset_id}</span>
            <span className={`mono pri ${t.priority}`}>{t.priority}</span>
            <span className="wo-title">
              {t.title}
              <span className="mono when">
                {t.created_at} / {t.status}
                {t.loto_required ? " / LOTO" : ""}
              </span>
            </span>
          </div>
        ))
      )}
    </section>
  );
}
