PY ?= python

.PHONY: data api web mcp test eval up down

data:
	$(PY) scripts/make_telemetry.py
	$(PY) scripts/ingest_manuals.py --rebuild

api:
	uvicorn copilot.api:app --reload --port 8000

web:
	cd web && npm install && npm run dev

mcp:
	$(PY) -m copilot.mcp_server

test:
	$(PY) -m pytest -q

eval:
	$(PY) -m eval.run_eval

up:
	docker compose up --build

down:
	docker compose down
