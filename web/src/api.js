const BASE = "/api";

export const getToken = () => localStorage.getItem("token");
export const setToken = (t) => localStorage.setItem("token", t);
export const clearToken = () => localStorage.removeItem("token");

export class ApiError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

async function request(path, { method = "GET", body, form, anon } = {}) {
  const headers = {};
  const token = getToken();
  if (token) headers.Authorization = `Bearer ${token}`;
  let payload;
  if (form) payload = form;
  else if (body !== undefined) {
    headers["Content-Type"] = "application/json";
    payload = JSON.stringify(body);
  }
  const res = await fetch(BASE + path, { method, headers, body: payload });
  if (res.status === 401 && !anon) {
    clearToken();
    window.dispatchEvent(new Event("auth:expired"));
    throw new ApiError(401, "Session expired");
  }
  if (!res.ok) {
    let msg = res.statusText;
    try {
      const j = await res.json();
      msg = j.detail || j.message || msg;
    } catch {}
    throw new ApiError(res.status, typeof msg === "string" ? msg : JSON.stringify(msg));
  }
  return res.status === 204 ? null : res.json();
}

export const api = {
  login: (username, password) => request("/auth/login", { method: "POST", body: { username, password }, anon: true }),
  me: () => request("/auth/me"),
  assets: () => request("/assets"),
  addAsset: (a) => request("/assets", { method: "POST", body: a }),
  bands: (id) => request(`/assets/${encodeURIComponent(id)}/bands`),
  telemetry: (id, n = 288) => request(`/telemetry/${encodeURIComponent(id)}?n=${n}`),
  chat: (thread_id, message) => request("/chat", { method: "POST", body: { thread_id, message } }),
  setSensors: (id, sensors) => request(`/assets/${encodeURIComponent(id)}/sensors`, { method: "PUT", body: sensors }),
  chatStream: async (thread_id, message, { onStatus, onToken }) => {
    const token = getToken();
    const res = await fetch(BASE + "/chat/stream", {
      method: "POST",
      headers: { "Content-Type": "application/json", ...(token ? { Authorization: `Bearer ${token}` } : {}) },
      body: JSON.stringify({ thread_id, message }),
    });
    if (res.status === 401) {
      clearToken();
      window.dispatchEvent(new Event("auth:expired"));
      throw new ApiError(401, "Session expired");
    }
    if (!res.ok || !res.body) throw new ApiError(res.status, res.statusText);
    const reader = res.body.getReader();
    const dec = new TextDecoder();
    let buf = "";
    let result = null;
    const handle = (block) => {
      for (const line of block.split("\n")) {
        if (!line.startsWith("data:")) continue;
        let ev;
        try { ev = JSON.parse(line.slice(5).trim()); } catch { continue; }
        if (ev.type === "status") onStatus?.(ev.text);
        else if (ev.type === "token") onToken?.(ev.text);
        else if (ev.type === "done") result = ev;
      }
    };
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      buf += dec.decode(value, { stream: true });
      const parts = buf.split("\n\n");
      buf = parts.pop();
      parts.forEach(handle);
    }
    if (buf.trim()) handle(buf);
    if (!result) throw new ApiError(0, "Stream ended early");
    return result;
  },
  integrations: () => request("/integrations"),
  addIntegration: (b) => request("/integrations", { method: "POST", body: b }),
  setIntegration: (id, b) => request(`/integrations/${encodeURIComponent(id)}`, { method: "PUT", body: b }),
  testIntegration: (id) => request(`/integrations/${encodeURIComponent(id)}/test`, { method: "POST" }),
  deleteIntegration: (id) => request(`/integrations/${encodeURIComponent(id)}`, { method: "DELETE" }),
  decide: (thread_id, approve, edits) =>
    request(`/chat/${encodeURIComponent(thread_id)}/decision`, { method: "POST", body: { approve, edits } }),
  tickets: (status = "") => request(`/tickets?status=${status}`),
  patchTicket: (id, body) => request(`/tickets/${id}`, { method: "PATCH", body }),
  events: (id) => request(`/tickets/${id}/events`),
  users: () => request("/users"),
  addUser: (u) => request("/users", { method: "POST", body: u }),
  manuals: () => request("/manuals"),
  uploadManual: (file, assetId) => {
    const form = new FormData();
    form.append("file", file);
    if (assetId) form.append("asset_id", assetId);
    return request("/manuals", { method: "POST", form });
  },
  deleteManual: (name) => request(`/manuals/${encodeURIComponent(name)}`, { method: "DELETE" }),
};

export const fmtDate = (s) => {
  if (!s) return "";
  const d = new Date(s);
  return isNaN(d) ? s : d.toLocaleString([], { dateStyle: "short", timeStyle: "short" });
};
