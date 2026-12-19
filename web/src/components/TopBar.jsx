import React from "react";
import { useAuth } from "../auth.js";
import Logo from "./Logo.jsx";

export default function TopBar({ view, onView, copilotOpen, onToggleCopilot }) {
  const { user, logout } = useAuth();
  const tabs = [
    ["assets", "Assets"],
    ["orders", "Work orders"],
    ...(user.role === "admin" ? [["library", "Library"], ["integrations", "Integrations"], ["users", "Users"]] : []),
  ];
  return (
    <header className="topbar">
      <Logo size={24} color="#fff" />
      <nav className="tabs">
        {tabs.map(([id, label]) => (
          <button key={id} className={view === id ? "active" : ""} onClick={() => onView(id)}>{label}</button>
        ))}
      </nav>
      <div className="spacer" />
      <button className={`top-btn ${copilotOpen ? "active" : ""}`} onClick={onToggleCopilot} aria-pressed={copilotOpen}>
        Copilot panel: {copilotOpen ? "On" : "Off"}
      </button>
      <span className="user-name">{user.name}</span>
      <span className="role-badge">{user.role}</span>
      <button className="top-btn" onClick={logout}>Sign out</button>
    </header>
  );
}
