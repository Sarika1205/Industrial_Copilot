import { useState } from "react";

const LEVELS = ["P1", "P2", "P3", "P4"];

export default function WorkOrderTag({ draft, busy, onDecide }) {
  const [title, setTitle] = useState(draft.title);
  const [priority, setPriority] = useState(draft.priority ?? "P3");
  const [description, setDescription] = useState(draft.description);
  const [loto, setLoto] = useState(draft.loto_required ?? true);

  const approve = () =>
    onDecide(true, { title, priority, description, loto_required: loto });

  return (
    <div className={`tag ${loto ? "loto" : ""}`}>
      <span className="hole" />
      <div className="tag-top">
        <span className="mono tag-kind">work order tag</span>
        <span className="mono tag-asset">{draft.asset_id}</span>
        {loto && <span className="mono tag-flag">LOTO</span>}
      </div>
      <div className="tear" />
      <label>
        <span>Title</span>
        <input value={title} onChange={(e) => setTitle(e.target.value)} />
      </label>
      <div className="tag-row">
        <label>
          <span>Priority</span>
          <select value={priority} onChange={(e) => setPriority(e.target.value)}>
            {LEVELS.map((l) => (
              <option key={l}>{l}</option>
            ))}
          </select>
        </label>
        <label className="check">
          <input type="checkbox" checked={loto} onChange={(e) => setLoto(e.target.checked)} />
          <span>Lockout required</span>
        </label>
      </div>
      <label>
        <span>Description</span>
        <textarea rows={5} value={description} onChange={(e) => setDescription(e.target.value)} />
      </label>
      {draft.evidence?.length > 0 && (
        <ul className="tag-ev">
          {draft.evidence.slice(0, 4).map((e, i) => (
            <li key={i}>{e}</li>
          ))}
        </ul>
      )}
      <div className="tag-actions">
        <button className="approve" disabled={busy || !title.trim()} onClick={approve}>
          Approve
        </button>
        <button className="back" disabled={busy} onClick={() => onDecide(false, null)}>
          Send back
        </button>
      </div>
    </div>
  );
}
