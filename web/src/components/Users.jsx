import React, { useCallback, useEffect, useState } from "react";
import { api } from "../api.js";

const EMPTY = { username: "", name: "", role: "technician", password: "" };

export default function Users() {
  const [users, setUsers] = useState([]);
  const [form, setForm] = useState(EMPTY);
  const [error, setError] = useState("");
  const set = (k) => (e) => setForm({ ...form, [k]: e.target.value });

  const load = useCallback(() => api.users().then(setUsers).catch((e) => setError(e.message)), []);
  useEffect(() => { load(); }, [load]);

  async function add(e) {
    e.preventDefault();
    setError("");
    try {
      await api.addUser(form);
      setForm(EMPTY);
      load();
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <div className="page">
      <div className="page-head"><h1>Users</h1></div>
      <div className="two-col">
        <section className="panel">
          <table className="data">
            <thead><tr><th>Username</th><th>Name</th><th>Role</th></tr></thead>
            <tbody>
              {users.map((u) => (
                <tr key={u.username}><td className="mono">{u.username}</td><td>{u.name}</td><td>{u.role}</td></tr>
              ))}
            </tbody>
          </table>
        </section>
        <form className="panel pad form-stack" onSubmit={add}>
          <h3>Add user</h3>
          <label className="field"><span>Username</span><input value={form.username} onChange={set("username")} required /></label>
          <label className="field"><span>Full name</span><input value={form.name} onChange={set("name")} required /></label>
          <label className="field"><span>Role</span>
            <select value={form.role} onChange={set("role")}>
              <option value="technician">technician</option>
              <option value="supervisor">supervisor</option>
              <option value="admin">admin</option>
            </select>
          </label>
          <label className="field"><span>Password</span><input type="password" value={form.password} onChange={set("password")} required /></label>
          {error && <div className="error-text">{error}</div>}
          <button className="btn primary">Create user</button>
        </form>
      </div>
    </div>
  );
}
