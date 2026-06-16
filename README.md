# Medical AI Chatbot

A portfolio-grade Medical AI Chatbot built with React, FastAPI, and a Retrieval-Augmented Generation pipeline. The assistant ingests trusted medical documents, retrieves relevant chunks, applies a medical safety layer, and returns cited answers with confidence signals.

> Safety: this project is for educational and portfolio use. It is not a medical device and does not replace professional medical advice.

## Features

- Chat interface with conversation history, citations, confidence, and retrieved chunks
- PDF, DOCX, and TXT ingestion
- Hybrid retrieval with semantic search plus BM25-style lexical scoring
- Optional `BAAI/bge-small-en-v1.5` embeddings and `BAAI/bge-reranker-large` reranking
- Emergency intent guardrails and required medical disclaimer
- JWT auth endpoints, message persistence, feedback endpoint, and health checks
- Docker Compose setup with PostgreSQL, backend, and frontend
- CI workflow for backend tests and frontend build

## Architecture

```mermaid
flowchart LR
  A["Medical Documents"] --> B["Document Loader"]
  B --> C["Text Chunking"]
  C --> D["Embedding Generation"]
  D --> E["Vector Store"]
  Q["User Question"] --> F["Hybrid Retriever"]
  E --> F
  F --> G["Re-ranker"]
  G --> H["Answer Service"]
  H --> I["Cited Response"]
  H --> J["Conversation Memory"]
```

## Local Setup

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The API runs at `http://localhost:8000` and exposes OpenAPI docs at `http://localhost:8000/docs`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

The app runs at `http://localhost:5173`.

### Docker Compose

```bash
docker compose up --build
```

## API

- `POST /api/chat`
- `POST /api/upload-document`
- `GET /api/history`
- `GET /api/conversation/{id}`
- `DELETE /api/conversation/{id}`
- `POST /api/feedback`
- `GET /api/health`
- `POST /api/auth/register`
- `POST /api/auth/login`

## Production Notes

- Replace `JWT_SECRET` before deployment.
- Use a managed PostgreSQL database on Render or another provider.
- Mount a persistent volume for `data/` and `vectorstore/`.
- For GPU inference, deploy embedding/reranker services separately or use a hosted inference endpoint.
- The fallback answer generator is extractive. Swap `ChatService._generate_answer` for an LLM call when model hosting is configured.

