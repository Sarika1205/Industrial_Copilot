import React, { useCallback, useEffect, useState } from "react";
import { api } from "./api.js";
import { useAuth } from "./auth.js";
import AssetSidebar from "./components/AssetSidebar.jsx";
import AssetView from "./components/AssetView.jsx";
import CopilotPanel from "./components/CopilotPanel.jsx";
import Integrations from "./components/Integrations.jsx";
import Library from "./components/Library.jsx";
import Login from "./components/Login.jsx";
import TopBar from "./components/TopBar.jsx";
import Users from "./components/Users.jsx";
import WorkOrders from "./components/WorkOrders.jsx";

function Shell() {
  const { user } = useAuth();
  const [view, setView] = useState("assets");
  const [assets, setAssets] = useState([]);
  const [selectedId, setSelectedId] = useState(null);
  const [copilotOpen, setCopilotOpen] = useState(true);
  const [seed, setSeed] = useState(null);

  const loadAssets = useCallback(() => api.assets().then((a) => {
    setAssets(a);
    setSelectedId((id) => id || a[0]?.id || null);
  }).catch(() => {}), []);

  useEffect(() => {
    loadAssets();
    const t = setInterval(loadAssets, 30000);
    return () => clearInterval(t);
  }, [loadAssets]);

  const asset = assets.find((a) => a.id === selectedId);
  const ask = (text) => {
    setSeed({ text, id: Date.now() });
    setCopilotOpen(true);
  };
  const adminOnly = user.role === "admin";

  return (
    <div className="shell">
      <TopBar view={view} onView={setView} copilotOpen={copilotOpen} onToggleCopilot={() => setCopilotOpen(!copilotOpen)} />
      <div className="main">
        {view === "assets" && (
          <AssetSidebar assets={assets} selected={selectedId} onSelect={setSelectedId} onAdded={(id) => { loadAssets(); setSelectedId(id); }} />
        )}
        <main className="content">
          {view === "assets" && (asset ? <AssetView key={asset.id} asset={asset} onAsk={ask} onChanged={loadAssets} /> : <div className="page muted">Select an asset.</div>)}
          {view === "orders" && <WorkOrders />}
          {view === "library" && adminOnly && <Library assets={assets} />}
          {view === "integrations" && adminOnly && <Integrations assets={assets} />}
          {view === "users" && adminOnly && <Users />}
        </main>
        {copilotOpen && <CopilotPanel asset={asset} seed={seed} />}
      </div>
    </div>
  );
}

export default function App() {
  const { user, loading } = useAuth();
  if (loading) return null;
  return user ? <Shell /> : <Login />;
}
