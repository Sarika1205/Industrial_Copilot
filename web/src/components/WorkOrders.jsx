import React, { useCallback, useEffect, useState } from "react";
import { api, fmtDate } from "../api.js";
import { useAuth } from "../auth.js";

const FILTERS = ["all", "submitted", "approved", "assigned", "in_progress", "done", "rejected"];
const label = (s) => s.replace("_", " ");

function Drawer({ ticket, onClose, onChanged }) {
  const { user } = useAuth();
  const [events, setEvents] = useState([]);
  const [techs, setTechs] = useState([]);
  const [assignee, setAssignee] = useState("");
  const [note, setNote] = useState("");
  const [error, setError] = useState("");
  const manager = user.role !== "technician";
  const mine = ticket.assignee === user.username;

  const loadEvents = useCallback(() => api.events(ticket.id).then(setEvents).catch((e) => setError(e.message)), [ticket.id]);
  useEffect(() => { loadEvents(); }, [loadEvents]);
  useEffect(() => {
    if (manager) api.users().then((u) => setTechs(u.filter((x) => x.role === "technician"))).catch(() => {});
  }, [manager]);

  async function patch(body) {
    setError("");
    try {
      await api.patchTicket(ticket.id, body);
      setNote("");
      await loadEvents();
      onChanged();
    } catch (e) {
      setError(e.message);
    }
  }

  const s = ticket.status;
  return (
    <div className="drawer-back" onClick={onClose}>
      <aside className="drawer" onClick={(e) => e.stopPropagation()}>
        <div className="panel-head">
          <h3><span className="mono">{ticket.id}</span> {ticket.title}</h3>
          <button className="link" onClick={onClose}>Close</button>
        </div>
        <div className="drawer-body">
          <dl className="kv">
            <dt>Asset</dt><dd className="mono">{ticket.asset_id}</dd>
            <dt>Priority</dt><dd>{ticket.priority}</dd>
            <dt>Status</dt><dd><span className={`st st-${s}`}>{label(s)}</span></dd>
            <dt>Assignee</dt><dd>{ticket.assignee || "Unassigned"}</dd>
            <dt>Created</dt><dd>{fmtDate(ticket.created_at)} by {ticket.created_by}</dd>
            <dt>LOTO</dt><dd>{ticket.loto_required ? <span className="loto">LOTO</span> : "Not required"}</dd>
          </dl>
          <div className="wo-label">Description</div>
          <p className="pre">{ticket.description}</p>
          {ticket.evidence && (
            <>
              <div className="wo-label">Evidence</div>
              <ul className="evidence">{[].concat(ticket.evidence).map((e, i) => <li key={i}>{typeof e === "string" ? e : JSON.stringify(e)}</li>)}</ul>
            </>
          )}
          <div className="wo-label">Actions</div>
          <div className="row gap wrap">
            {manager && s === "submitted" && (
              <>
                <button className="btn primary" onClick={() => patch({ status: "approved" })}>Approve</button>
                <button className="btn danger" onClick={() => patch({ status: "rejected" })}>Reject</button>
              </>
            )}
            {manager && ["approved", "assigned"].includes(s) && (
              <>
                <select value={assignee} onChange={(e) => setAssignee(e.target.value)}>
                  <option value="">Select technician</option>
                  {techs.map((t) => <option key={t.username} value={t.username}>{t.name} ({t.username})</option>)}
                </select>
                <button className="btn primary" disabled={!assignee} onClick={() => patch({ assignee, status: "assigned" })}>Assign</button>
              </>
            )}
            {user.role === "technician" && mine && s === "assigned" && <button className="btn primary" onClick={() => patch({ status: "in_progress" })}>Start</button>}
            {user.role === "technician" && mine && s === "in_progress" && <button className="btn primary" onClick={() => patch({ status: "done" })}>Mark done</button>}
          </div>
          <div className="row gap note-row">
            <input placeholder="Add a note" value={note} onChange={(e) => setNote(e.target.value)} />
            <button className="btn" disabled={!note.trim()} onClick={() => patch({ note })}>Add note</button>
          </div>
          {error && <div className="error-text">{error}</div>}
          <div className="wo-label">History</div>
          <table className="data compact">
            <thead><tr><th>When</th><th>By</th><th>Action</th><th>Note</th></tr></thead>
            <tbody>
              {events.map((e, i) => (
                <tr key={i}><td className="mono">{fmtDate(e.at)}</td><td>{e.by}</td><td>{e.action}</td><td>{e.note}</td></tr>
              ))}
              {!events.length && <tr><td colSpan={4} className="muted">No history.</td></tr>}
            </tbody>
          </table>
        </div>
      </aside>
    </div>
  );
}

export default function WorkOrders() {
  const [tickets, setTickets] = useState([]);
  const [filter, setFilter] = useState("all");
  const [selected, setSelected] = useState(null);
  const [error, setError] = useState("");

  const load = useCallback(() => {
    api.tickets(filter === "all" ? "" : filter).then((t) => {
      setTickets(t);
      setSelected((cur) => (cur ? t.find((x) => x.id === cur.id) || cur : cur));
    }).catch((e) => setError(e.message));
  }, [filter]);
  useEffect(() => { load(); }, [load]);

  return (
    <div className="page">
      <div className="page-head"><h1>Work orders</h1></div>
      <div className="seg wide">
        {FILTERS.map((f) => <button key={f} className={filter === f ? "active" : ""} onClick={() => setFilter(f)}>{label(f)}</button>)}
      </div>
      {error && <div className="error-text">{error}</div>}
      <section className="panel">
        <table className="data hover">
          <thead><tr><th>ID</th><th>Asset</th><th>Title</th><th>Priority</th><th>Status</th><th>Assignee</th><th>Created</th></tr></thead>
          <tbody>
            {tickets.map((t) => (
              <tr key={t.id} onClick={() => setSelected(t)}>
                <td className="mono">{t.id}</td>
                <td className="mono">{t.asset_id}</td>
                <td>{t.title} {t.loto_required && <span className="loto">LOTO</span>}</td>
                <td>{t.priority}</td>
                <td><span className={`st st-${t.status}`}>{label(t.status)}</span></td>
                <td>{t.assignee || <span className="muted">-</span>}</td>
                <td className="mono">{fmtDate(t.created_at)}</td>
              </tr>
            ))}
            {!tickets.length && <tr><td colSpan={7} className="muted">No work orders.</td></tr>}
          </tbody>
        </table>
      </section>
      {selected && <Drawer ticket={selected} onClose={() => setSelected(null)} onChanged={load} />}
    </div>
  );
}
