const BASE = "/api";

async function request(path, options = {}) {
  const res = await fetch(BASE + path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) {
    const detail = await res.text().catch(() => "");
    throw new Error(`${res.status} ${detail.slice(0, 200)}`.trim());
  }
  return res.json();
}

export const getAssets = () => request("/assets");

export const getTelemetry = (assetId, n = 288) =>
  request(`/telemetry/${encodeURIComponent(assetId)}?n=${n}`);

export const sendChat = (threadId, message) =>
  request("/chat", {
    method: "POST",
    body: JSON.stringify({ thread_id: threadId, message }),
  });

export const decide = (threadId, approve, edits = null) =>
  request(`/chat/${encodeURIComponent(threadId)}/decision`, {
    method: "POST",
    body: JSON.stringify({ approve, edits }),
  });

export const getTickets = () => request("/tickets");

export const getLatestEval = () => request("/evals/latest");
