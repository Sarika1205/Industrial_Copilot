import React, { useState } from "react";
import { useAuth } from "../auth.js";
import Logo from "./Logo.jsx";

export default function Login() {
  const { login } = useAuth();
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function submit(e) {
    e.preventDefault();
    setBusy(true);
    setError("");
    try {
      await login(username.trim(), password);
    } catch (err) {
      setError(err.status === 401 ? "Invalid username or password." : err.message);
      setBusy(false);
    }
  }

  return (
    <div className="login-page">
      <form className="login-box panel" onSubmit={submit}>
        <div className="login-logo"><Logo size={34} color="#1F5FA8" /></div>
        <label className="field">
          <span>Username</span>
          <input value={username} onChange={(e) => setUsername(e.target.value)} autoFocus autoComplete="username" />
        </label>
        <label className="field">
          <span>Password</span>
          <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} autoComplete="current-password" />
        </label>
        {error && <div className="error-text">{error}</div>}
        <button className="btn primary block" disabled={busy || !username || !password}>Sign in</button>
        <p className="muted small">Demo: admin/admin123, supervisor/super123, tech/tech123</p>
      </form>
    </div>
  );
}
