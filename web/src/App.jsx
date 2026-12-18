import { useCallback, useEffect, useRef, useState } from "react";
import PlantFloor from "./components/PlantFloor.jsx";
import ChatPanel from "./components/ChatPanel.jsx";
import InstrumentPanel from "./components/InstrumentPanel.jsx";
import TicketLog from "./components/TicketLog.jsx";
import { decide, getAssets, sendChat } from "./api.js";

const newThread = () => crypto.randomUUID().replace(/-/g, "");

export default function App() {
  const [assets, setAssets] = useState([]);
  const [selected, setSelected] = useState(null);
  const [view, setView] = useState("desk");
  const [threadId, setThreadId] = useState(newThread);
  const [messages, setMessages] = useState([]);
  const [pending, setPending] = useState(null);
  const [filed, setFiled] = useState(null);
  const [busy, setBusy] = useState(false);
  const [offline, setOffline] = useState(false);
  const [ticketTick, setTicketTick] = useState(0);
  const timer = useRef(null);

  const refreshAssets = useCallback(async () => {
    try {
      const list = await getAssets();
      setAssets(list);
      setSelected((cur) => cur ?? list[0]?.id ?? null);
      setOffline(false);
    } catch {
      setOffline(true);
    }
  }, []);

  useEffect(() => {
    refreshAssets();
    timer.current = setInterval(refreshAssets, 20000);
    return () => clearInterval(timer.current);
  }, [refreshAssets]);

  const absorb = (res) => {
    setMessages((m) => [
      ...m,
      {
        role: "assistant",
        text: res.reply ?? "",
        trace: res.tool_trace ?? [],
        agent: res.agent ?? null,
      },
    ]);
    setPending(res.pending_ticket ?? null);
    if (res.ticket) {
      setFiled(res.ticket);
      setTicketTick((t) => t + 1);
      refreshAssets();
    }
  };

  const send = async (text) => {
    if (!text.trim() || busy) return;
    setFiled(null);
    setMessages((m) => [...m, { role: "user", text }]);
    setBusy(true);
    try {
      absorb(await sendChat(threadId, text));
    } catch (err) {
      setMessages((m) => [
        ...m,
        { role: "assistant", text: `The copilot service did not answer (${err.message}).`, trace: [] },
      ]);
    } finally {
      setBusy(false);
    }
  };

  const resolve = async (approve, edits) => {
    setBusy(true);
    try {
      const res = await decide(threadId, approve, edits);
      setPending(null);
      absorb(res);
    } catch (err) {
      setMessages((m) => [
        ...m,
        { role: "assistant", text: `Decision failed (${err.message}).`, trace: [] },
      ]);
    } finally {
      setBusy(false);
    }
  };

  const reset = () => {
    setThreadId(newThread());
    setMessages([]);
    setPending(null);
    setFiled(null);
  };

  return (
    <div className="shell">
      <PlantFloor
        assets={assets}
        selected={selected}
        onSelect={setSelected}
        threadId={threadId}
        onReset={reset}
      />
      <main className="main">
        <header className="topbar">
          <nav className="tabs">
            <button className={view === "desk" ? "on" : ""} onClick={() => setView("desk")}>
              Desk
            </button>
            <button className={view === "tickets" ? "on" : ""} onClick={() => setView("tickets")}>
              Work orders
            </button>
          </nav>
          {offline && <span className="offline">API unreachable</span>}
        </header>
        {view === "desk" ? (
          <div className="desk">
            <ChatPanel
              messages={messages}
              pending={pending}
              filed={filed}
              busy={busy}
              onSend={send}
              onDecide={resolve}
            />
            <InstrumentPanel assetId={selected} assets={assets} />
          </div>
        ) : (
          <TicketLog refreshKey={ticketTick} />
        )}
      </main>
    </div>
  );
}
