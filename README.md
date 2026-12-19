# Industrial Copilot

A maintenance copilot for the plant floor. Ask it how to lock out a pump, why a press is running hot, or what alarm A-214 means; it answers from the plant's own manuals, reads the sensor history, and drafts a work order that a person approves before anything is filed.

Everything runs on one box. Manuals, sensor logs and prompts never leave the site network: the LLM is Llama 3.2 (3B) served by Ollama, embeddings are computed locally, and the containers make no outbound calls at runtime.

## How it fits together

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

Two agents share one LangGraph state machine:

- **Retriever** answers from the manuals. It always searches before it speaks, and lockout steps are copied from the manual in order, with valve and disconnect ids intact.
- **Triage** handles live condition questions. It scores the latest telemetry, pulls the matching troubleshooting section, writes a finding with causes and checks, and drafts a work order when enough of the window is out of family.

A 3B model skips obvious tool calls often enough to matter, so the first call each agent needs is made for it. The model still decides what to say and whether to search again. Approval is a real LangGraph `interrupt`; the graph is checkpointed in SQLite, so a pending ticket survives an API restart.

Guardrails (`copilot/guardrails.py`) are deliberately boring regexes: requests to defeat interlocks or skip lockout are refused before the model sees them, off-topic chat is turned away, asset ids are normalised (`prs07` → `PRS-07`), and if the model drops its citations they are put back from the search results.

## Accounts and work orders

Three roles, local accounts (PBKDF2 hashes, signed bearer tokens, 12 h expiry):

| Role | Can do |
|---|---|
| Technician | Ask the copilot, submit drafted work orders, start and close jobs assigned to them, add notes |
| Supervisor | See every work order, approve or reject, assign to a technician |
| Admin | Everything above, plus users, assets and the manual library |

Work orders move `submitted → approved → assigned → in_progress → done` (or `rejected`). Each transition is checked against the role and written to an audit trail with who and when. Technicians only see orders they raised or were assigned.

Demo logins are seeded on first start: `admin / admin123`, `supervisor / super123`, `tech / tech123`. Change them, and set `IC_SECRET_KEY`, before using this anywhere real.

## Manual library and assets

Admins upload PDF, Markdown or text manuals from the Library page and optionally tie each one to an asset. PDFs are converted page by page, indexed in the background, and searchable as soon as the status shows `indexed`. Uploading a file with the same name replaces the previous revision's chunks. Uploaded files live in a Docker volume, so they survive rebuilds.

The asset register starts from the demo plant and is editable by admins. Assets without a telemetry feed show `no data` and still get manual search and work orders.

## Sensors and integrations

Every asset has its own sensor list (key, name, unit, normal range), edited by an admin from the asset page. Readings are stored long-form (`ts, asset, sensor, value`), so a food plant can track humidity and a pharma line can track differential pressure without code changes. The anomaly model for an asset trains itself once it has 200 readings and retrains when its sensor list changes.

Data gets in through the Integrations page:

| Kind | How it works |
|---|---|
| OPC UA | Polls node ids from the PLC or SCADA server at a set interval |
| MQTT | Subscribes to a topic prefix; payload is a number or `{"value": ...}` |
| HTTP | Historians or scripts `POST /api/ingest` with an `X-Ingest-Key` header |
| Simulator | Generates plausible values for mapped sensors, for demos and commissioning |

Each integration maps source tags (`ns=2;s=PLC7.Oil.Temp`, `line7/press/oil_temp`) to an asset and sensor. Connections are read-only and stay on the plant network.

## Quickstart

Ollama runs on the host, so the GPU driver stays out of the containers:

```bash
ollama pull llama3.2:3b
docker compose up --build
```

- UI: http://localhost:3000 (sign in with one of the demo accounts below)
- API docs: http://localhost:8000/docs
- MCP (streamable HTTP): http://localhost:8765/mcp

The first start generates the telemetry, trains the anomaly models and indexes the manuals, which takes a minute or two.

Without Docker (Python 3.11, Node 20):

```bash
python -m venv .venv && . .venv/bin/activate
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
make data
make api            # terminal 1
make web            # terminal 2, Vite dev server on :5173 with /api proxied
```

## Manuals and retrieval

`data/manuals/` holds 20 documents for a fictional plant: 12 equipment manuals (presses, compressors, a boiler, a chiller, a crane, a welding cell, a standby generator and so on) and 8 site procedures (energy control program, hydraulic safety, electrical isolation, confined space, vibration analysis, lubrication, thermography, compressed air).

They are split by heading into ~300-character chunks with 80 characters of overlap, about 1,100 in total. Each chunk is embedded with its heading path (`PMP-11 Coolant Pump > 4. Lockout/Tagout > 4.2 Steps`) using `all-MiniLM-L6-v2`, and stored in ChromaDB with cosine distance.

Three details do most of the work:

1. **Small-to-big.** Ranking happens on small chunks, but the model receives the whole section the chunk came from, so a numbered procedure is never cut in half.
2. **Asset first.** When a question names an asset, its own manual fills up to three of the four slots and plant-wide procedures get the rest.
3. **Exact codes.** Alarm codes, part numbers and isolation point ids (`A-214`, `E-HPU03-01`) are looked up by exact match as well, because embeddings blur them together.

## Anomaly detection

`scripts/make_telemetry.py` writes 14 days of 5-minute readings (temperature, pressure, vibration) for four assets, with shift patterns, weekend lulls, correlated noise and one fault each:

| Asset | Fault | What it looks like |
|---|---|---|
| PRS-07 hydraulic press | Hydraulic oil overheating | Slow temperature ramp to ~66 C over two days |
| CMP-02 screw compressor | Pressure instability | Intermittent pressure spikes |
| PMP-11 coolant pump | Bearing wear | Vibration rising with harmonics |
| CNV-04 conveyor | One brief jam | Single short excursion, otherwise healthy |

Each asset gets its own `IsolationForest`, trained on the first 10 days only. Features are the three signals standardised against that baseline, plus 12-sample rolling mean and standard deviation and the first difference of each. `detect()` scores the latest window and reports how many readings are out of family, the signal that deviates most, and its peak against the normal band. `status()` turns the last three hours into `ok`, `watch` or `alarm` for the plant floor view.

## MCP server

The same three tools are exposed over the Model Context Protocol, so a CMMS, a historian dashboard or another agent can use them without going through chat:

```bash
python -m copilot.mcp_server               # stdio
python -m copilot.mcp_server --http 8765   # streamable HTTP
```

`create_ticket` over MCP only returns a draft unless the caller passes `confirmed=true`, which it should do after a person has looked at it.

## Evaluation

`eval/questions.jsonl` has 50 questions across all 20 manuals, each with the document that answers it and the facts the answer must contain.

```bash
make eval                         # retrieval only, no LLM needed
python -m eval.run_eval --answers # full graph: routing, citations, answer facts
```

Current retrieval numbers (top 4, `eval/results/latest.json`):

| Metric | Value |
|---|---|
| hit@4 | 0.96 |
| MRR | 0.94 |
| facts present in retrieved context | 0.86 |

The two misses are questions whose answer sits in a long plant-wide document where a neighbouring section ranks higher.

## Tests

```bash
make test
```

12 tests cover the ticket store, the anomaly models against the injected faults, chunking, the guardrails, and the triage path end to end with a scripted model in place of Ollama (draft, interrupt, approve, file).

## Layout

```
copilot/
  config.py        paths, model names, asset register (env-overridable)
  state.py         graph state and the pydantic shapes shared across modules
  prompts.py       router, retriever and triage prompt templates
  guardrails.py    input checks, asset id parsing, citation enforcement
  graph.py         the LangGraph state machine, chat() and decide()
  llm.py           Ollama client
  api.py           FastAPI app
  mcp_server.py    MCP server over the same tools
  tools/
    manuals.py     chunking, ChromaDB index, hybrid search
    anomaly.py     Isolation Forest per asset
    tickets.py     SQLite work orders
web/               React + Vite front end, served by nginx in production
copilot/auth.py    local accounts, roles, tokens
copilot/library.py manual uploads and the asset register
scripts/           telemetry generator, manual indexer
data/              manuals and generated telemetry
eval/              question set, runner, latest results
tests/
```

## Known limitations

- Answers stream token by token, so the first words appear in a second or two, but on a CPU the full answer still takes 20-40 s. Llama 3.2 3B sometimes pads an answer or cites a second, less relevant section. Swapping `OLLAMA_MODEL` for an 8B model improves answers at roughly three times the latency.
- The four demo assets run on synthetic CSV history; anything connected through an integration is real.
- Work orders live in SQLite. Pushing them to an actual CMMS is the obvious next step, and the MCP server is the intended seam for it.
- The guardrails are a backstop, not a safety system. The lockout procedure on the wall is still the authority.

## License

MIT, see [LICENSE](LICENSE).
