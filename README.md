# Industrial Copilot

[![CI](https://github.com/Sarika1205/Industrial_Copilot/actions/workflows/ci.yml/badge.svg)](https://github.com/Sarika1205/Industrial_Copilot/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

An AI maintenance copilot for the plant floor. Ask it how to lock out a pump, why a press is running hot, or what alarm A-214 means. It answers from the plant's own manuals with citations, reads the sensor history, flags anomalies, and drafts a work order that a person must approve before anything is filed.

Built with LangGraph (multi-agent graph with human-in-the-loop approval), hybrid RAG over ChromaDB, per-asset Isolation Forest anomaly models, FastAPI, an MCP server, and a React front end.

## Live demo

**https://industrial-copilot-sarika.vercel.app**

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Supervisor | `supervisor` | `super123` |
| Technician | `tech` | `tech123` |

The API runs on Render's free tier and sleeps when idle, so the first request after a pause can take about a minute. The demo uses a hosted OpenAI-compatible model (`openai/gpt-oss-120b` on Groq) and runs with `IC_PUBLIC_DEMO=1`, which disables live MQTT / OPC UA connections. Demo data is reset whenever the instance restarts.

## Features

- **Grounded answers.** Hybrid retrieval over 20 maintenance manuals and site procedures; every answer cites `[file § section]`, and lockout steps are reproduced in order with isolation-point ids intact.
- **Condition triage.** Scores recent telemetry with a per-asset Isolation Forest, pulls the matching troubleshooting section, and explains likely causes and checks.
- **Human-approved work orders.** Drafts pause the graph with a LangGraph `interrupt`; nothing is filed until a person approves or sends it back. Pending drafts survive an API restart (SQLite checkpointer).
- **Role-based access.** Technician, supervisor and admin roles; work-order lifecycle with an audit trail.
- **Manual library.** Admins upload PDF, Markdown or text manuals, indexed in the background.
- **Configurable sensors and integrations.** Per-asset sensor lists; data via OPC UA, MQTT, HTTP ingest, or a simulator.
- **Streaming chat.** Answers stream token by token to the web UI.
- **MCP server.** The same tools are exposed over the Model Context Protocol for other agents or a CMMS.
- **Safety guardrails.** Requests to bypass interlocks or skip lockout are refused before they reach the model.
- **Offline-capable.** With Ollama, the whole stack runs on one box with no outbound calls.

## Architecture

Agent graph (`copilot/graph.py`):

```mermaid
flowchart LR
    Q([question]) --> guard
    guard -- bypass / off-topic --> R([refusal])
    guard --> dispatch
    dispatch -- manuals --> retriever
    dispatch -- condition --> triage
    retriever <--> rt[search_manuals]
    retriever --> finalize --> A([answer + citations])
    triage <--> tt[detect_anomaly<br/>search_manuals]
    triage --> finalize
    triage -- draft --> review{{interrupt:<br/>engineer approves}}
    review -- approve --> WO[(work order)]
    review -- send back --> A
```

Components:

```mermaid
flowchart TB
    subgraph Clients
        UI[React + Vite web app]
        MCPC[MCP client / other agent]
    end
    subgraph Backend[FastAPI service]
        API[REST + streaming API<br/>auth, roles]
        G[LangGraph agent graph]
        MCP[MCP server]
        RAG[Hybrid retrieval]
        AD[Isolation Forest models]
        TK[Work orders + audit]
        INT[Integrations<br/>OPC UA / MQTT / HTTP / simulator]
    end
    subgraph Storage
        CH[(ChromaDB)]
        SQL[(SQLite: users, tickets,<br/>checkpoints, telemetry)]
    end
    LLM[[Ollama or OpenAI-compatible API]]

    UI --> API --> G
    MCPC --> MCP
    G --> LLM
    G --> RAG --> CH
    G --> AD --> SQL
    G --> TK --> SQL
    MCP --> RAG & AD & TK
    INT --> SQL
```

- **Guard** runs regex checks: bypass requests and off-topic chat are refused, and asset ids are normalised (`prs07` to `PRS-07`).
- **Dispatch (router)** sends manual questions to the retriever and condition questions to triage.
- **Retriever** always searches before answering and cites its sources. If the model drops its citations, they are restored from the search results.
- **Triage** scores the latest telemetry, pulls the matching troubleshooting section, writes a finding, and drafts a work order when enough of the window is out of family.
- **Review** is a real `interrupt`; the graph resumes only on an approve or reject decision.

Small local models often skip obvious tool calls, so the first call each agent needs is made for it. The model still decides what to say and whether to search again.

### Retrieval

Manuals are split by heading into chunks of about 300 characters with 80 characters of overlap (1,113 chunks for the demo corpus). Each chunk is embedded with its heading path (for example `PMP-11 Coolant Pump > 4. Lockout/Tagout > 4.2 Steps`) using `all-MiniLM-L6-v2` and stored in ChromaDB with cosine distance.

1. **Small-to-big.** Ranking uses small chunks, but the model receives the whole section, so a numbered procedure is never cut in half.
2. **Asset first.** When a question names an asset, its own manual fills up to three of the four slots; plant-wide procedures fill the rest.
3. **Exact codes.** Alarm codes, part numbers and isolation-point ids (`A-214`, `E-HPU03-01`) are also matched exactly, because embeddings blur them together.

### Anomaly detection

Each asset gets its own `IsolationForest` (200 trees), trained on a healthy baseline. Features are each signal standardised against that baseline, plus 12-sample rolling mean and standard deviation and the first difference. `detect()` scores a window and reports how many readings are out of family, the worst signal and its peak against the normal band; `status()` turns the last three hours into `ok`, `watch` or `alarm`. Assets fed through integrations train automatically once they have 200 readings and retrain when their sensor list changes.

The demo plant's telemetry is synthetic (`scripts/make_telemetry.py`): 14 days at 5-minute intervals for four assets, each with one injected fault in the final days, and models are trained on the first 10 days only. See [data/telemetry/README.md](data/telemetry/README.md).

| Asset | Injected fault |
|---|---|
| PRS-07 hydraulic press | Hydraulic oil overheating (slow temperature ramp) |
| CMP-02 screw compressor | Intermittent pressure spikes |
| PMP-11 coolant pump | Bearing wear (rising vibration with harmonics) |
| CNV-04 conveyor | One brief jam, otherwise healthy |

### Work-order approval

Work orders move `submitted → approved → assigned → in_progress → done` (or `rejected`). Each transition is checked against the user's role and written to an audit trail. Technicians see only the orders they raised or were assigned.

| Role | Permissions |
|---|---|
| Technician | Ask the copilot, submit drafted work orders, start and close assigned jobs, add notes |
| Supervisor | See all work orders, approve or reject, assign to a technician |
| Admin | Everything above, plus users, assets, sensors, integrations and the manual library |

Passwords are stored as PBKDF2-SHA256 hashes; the API issues HMAC-signed bearer tokens with a 12-hour expiry. Chat threads are namespaced per user, so one user cannot resume another user's draft.

## Evaluation

`eval/questions.jsonl` contains 50 questions across all 20 manuals, each labelled with the document that answers it and the facts the answer must contain.

```bash
make eval                          # retrieval metrics, no LLM needed
python -m eval.run_eval --answers  # full graph: routing, citations, answer facts
```

Retrieval results from [`eval/results/latest.json`](eval/results/latest.json) (top 4, 1,113 chunks indexed):

| Metric | Value |
|---|---|
| Questions | 50 |
| hit@4 | 0.96 |
| MRR | 0.937 |
| Context fact recall | 0.86 |

The two misses (q43, q44) are questions whose answer sits in a long plant-wide document where a neighbouring section ranks higher.

## Tech stack

| Layer | Technology |
|---|---|
| Agents | LangGraph, LangChain Core, SQLite checkpointer |
| LLM | Ollama (Llama 3.2 3B by default) or any OpenAI-compatible API |
| Retrieval | ChromaDB, `all-MiniLM-L6-v2` (sentence-transformers or ONNX Runtime) |
| Anomaly detection | scikit-learn Isolation Forest, pandas, NumPy |
| API | FastAPI, Uvicorn, Pydantic |
| Integrations | MCP (Model Context Protocol), OPC UA (`asyncua`), MQTT (`paho-mqtt`) |
| Front end | React 18, Vite, Recharts |
| Ops | Docker, docker compose, GitHub Actions, Render, Vercel |

## Getting started

### Docker (recommended)

Prerequisites: Docker and [Ollama](https://ollama.com) on the host.

```bash
ollama pull llama3.2:3b
docker compose up --build
```

- Web UI: http://localhost:3000
- API docs (OpenAPI): http://localhost:8000/docs
- MCP (streamable HTTP): http://localhost:8765/mcp

The first start generates telemetry, trains the anomaly models and indexes the manuals, which takes a minute or two.

### Without Docker

Prerequisites: Python 3.11, Node 20, and Ollama (or an OpenAI-compatible API key).

```bash
python -m venv .venv && source .venv/bin/activate
pip install torch --index-url https://download.pytorch.org/whl/cpu   # CPU-only PyTorch
pip install -r requirements.txt
cp .env.example .env    # optional, see Configuration

make data   # generate telemetry and index the manuals
make api    # terminal 1: API on :8000
make web    # terminal 2: Vite dev server on :5173, /api proxied to :8000
```

To skip PyTorch entirely, install `requirements-demo.txt` and set `FN_EMBED_BACKEND=onnx`. To use a hosted model instead of Ollama, set `LLM_BASE_URL`, `LLM_API_KEY` and `LLM_MODEL`.

### MCP server

```bash
make mcp                                   # stdio
python -m copilot.mcp_server --http 8765   # streamable HTTP
```

Tools: `search_manuals`, `detect_anomaly`, `create_ticket`. `create_ticket` returns only a draft unless the caller passes `confirmed=true` after a person has reviewed it.

## Configuration

All settings are environment variables; see [.env.example](.env.example). None are required for local use.

| Variable | Default | Purpose |
|---|---|---|
| `OLLAMA_URL` | `http://localhost:11434` | Ollama server |
| `OLLAMA_MODEL` | `llama3.2:3b` | Ollama chat model |
| `LLM_BASE_URL` | empty | OpenAI-compatible endpoint; when set, used instead of Ollama |
| `LLM_API_KEY` | empty | API key for `LLM_BASE_URL` |
| `LLM_MODEL` | `openai/gpt-oss-120b` | Model name for `LLM_BASE_URL` |
| `FN_EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Embedding model |
| `FN_EMBED_BACKEND` | `st` | `st` (sentence-transformers) or `onnx` (no PyTorch) |
| `FN_DATA_DIR` | `./data` | Manuals and telemetry |
| `FN_CHROMA_DIR` | `./.chroma` | ChromaDB index |
| `FN_TICKETS_DB` | `./.state/tickets.db` | Users, work orders and assets (SQLite); its folder also holds telemetry and the token key |
| `FN_CHECKPOINT_DB` | `./.state/graph.db` | LangGraph checkpoints |
| `FN_MODEL_PATH` | `./.state/iforest.joblib` | Trained anomaly models |
| `IC_SECRET_KEY` | random, stored in `.state/secret.key` | Token signing key |
| `IC_INGEST_KEY` | `change-me` | Shared secret for `POST /ingest` (`X-Ingest-Key` header) |
| `IC_PUBLIC_DEMO` | unset | Any non-empty value disables outbound integrations (MQTT, OPC UA) |

## Tests

```bash
make test     # or: pytest -q
```

12 tests cover the ticket store, the anomaly models against the injected faults, chunking, the guardrails, and the triage path end to end with a scripted model in place of the LLM (draft, interrupt, approve, file). CI ([.github/workflows/ci.yml](.github/workflows/ci.yml)) runs `ruff check`, the test suite, and a production build of the web app on every push and pull request.

## Deployment

The public demo deploys automatically from `main`:

- **API on Render**: Docker service built from [`Dockerfile.render`](Dockerfile.render). It installs `requirements-demo.txt` (no PyTorch; embeddings via ONNX Runtime), builds the telemetry and search index into the image, and fits a 512 MB instance. Configure `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL`, `IC_SECRET_KEY`, `IC_INGEST_KEY` and `IC_PUBLIC_DEMO=1` as Render environment variables.
- **Web on Vercel**: project root `web/`. [`web/vercel.json`](web/vercel.json) builds with Vite and rewrites `/api/*` to the Render service, so the browser talks to a single origin.

For a self-hosted plant deployment, use `docker compose` with the main [`Dockerfile`](Dockerfile), which bakes the embedding model into the image so the container needs no internet access at runtime. Ports are bound to localhost.

## Project structure

```
copilot/
  api.py              FastAPI app: auth, assets, telemetry, tickets, manuals, integrations
  streaming.py        streaming chat endpoint
  graph.py            LangGraph state machine: guard, dispatch, retriever, triage, review
  prompts.py          router, retriever and triage prompts
  guardrails.py       input checks, asset id parsing, citation enforcement
  llm.py              Ollama or OpenAI-compatible chat model
  auth.py             users, roles, password hashing, signed tokens
  library.py          manual uploads and the asset register
  integrations.py     OPC UA, MQTT, HTTP ingest, simulator
  telemetry_store.py  long-form sensor readings (SQLite)
  mcp_server.py       MCP server over the same tools
  config.py           environment-driven settings
  tools/
    manuals.py        chunking, ChromaDB index, hybrid search
    anomaly.py        Isolation Forest per asset
    tickets.py        work orders and audit trail (SQLite)
web/                  React + Vite front end (nginx in Docker, Vercel in the demo)
scripts/              telemetry generator, manual indexer
data/                 demo manuals and telemetry
eval/                 question set, runner, latest results
tests/                pytest suite
Dockerfile            self-hosted image (CPU PyTorch, model baked in)
Dockerfile.render     slim demo image (ONNX, hosted LLM)
docker-compose.yml    API + web for a single box
```

## Security notes

- The demo accounts are seeded on first start from `SEED_USERS` in `copilot/auth.py` and exist for demonstration only. For a real deployment, replace them before first start and create real users from the admin Users page.
- Set `IC_SECRET_KEY` and `IC_INGEST_KEY` to long random values; the ingest key defaults to `change-me`.
- The API allows all CORS origins for convenience; restrict this before exposing it beyond a trusted network.
- Secrets belong in environment variables or the hosting provider's secret store, never in the repository. `.env` is git-ignored.
- The guardrails are a backstop, not a safety system. The site's lockout procedure remains the authority.

## Limitations

- On a CPU, Llama 3.2 3B streams its first words in a second or two, but a full answer takes 20-40 s and is sometimes padded or cites a less relevant section. A larger or hosted model gives better answers.
- The four demo assets run on synthetic history; only data connected through an integration is real.
- Work orders live in SQLite. Pushing them to a real CMMS is the natural next step, and the MCP server is the intended interface for it.
- Single-process design: integrations and background indexing run inside the API process.

## License

[MIT](LICENSE)
