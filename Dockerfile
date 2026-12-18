FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    HF_HOME=/opt/hf \
    FN_DATA_DIR=/app/data \
    FN_CHROMA_DIR=/app/.chroma \
    FN_TICKETS_DB=/app/.state/tickets.db \
    FN_CHECKPOINT_DB=/app/.state/graph.db \
    FN_MODEL_PATH=/app/.state/iforest.joblib

WORKDIR /app

# CPU-only torch first, otherwise sentence-transformers pulls the CUDA wheels (~2 GB).
RUN pip install torch --index-url https://download.pytorch.org/whl/cpu

COPY requirements.txt .
RUN pip install -r requirements.txt

# Bake the embedding model into the image so the container never needs the internet.
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')"

RUN useradd --create-home --uid 1000 fieldnote \
    && mkdir -p /app/.chroma /app/.state \
    && chown -R fieldnote:fieldnote /app /opt/hf

COPY --chown=fieldnote:fieldnote . .

USER fieldnote
EXPOSE 8000 8765

# compose overrides this to also start the MCP server.
CMD ["uvicorn", "copilot.api:app", "--host", "0.0.0.0", "--port", "8000"]
