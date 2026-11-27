# CareFlow AI
Healthcare operations portfolio prototype using synthetic appointment data. React/TypeScript dashboard, Node.js/Express gateway, Python/FastAPI API, PostgreSQL (SQLite for local tests), optional BigQuery export and optional LLM administrative summaries.

## Quick start
Install Docker with Compose. From the repository root run `docker compose up --build`, then open http://localhost:3000 and select **Load demo data**. Add appointments using DEMO-number IDs, change statuses and generate an operational summary. Stop with `docker compose down`. To delete demo data use `docker compose down -v`.

## Architecture
Browser → Express gateway → FastAPI → PostgreSQL. The API is a single service with separate appointment, analytics and summary endpoints, not three independently deployed microservices. BigQuery is an optional batch export, not the live dashboard source. The default summary is deterministic, not AI inference. Set OPENAI_API_KEY in a local .env file for optional LLM calls (may incur costs); only aggregate counts are sent. Human review is required. No clinical advice.

## Tests
`cd backend`, install requirements plus pytest and httpx, then `pytest -q`. With Compose running, run `python tests/smoke.py` from root. GitHub Actions runs API tests, frontend build and HTTP integration smoke. No browser automation is included.

## Cloud
See [deployment notes](docs/cloud.md) for AWS/GCP and BigQuery. Kubernetes manifests are templates, not proof of deployment or scaling. No authentication, authorization, real patient data, HIPAA compliance or production readiness is claimed. Keep local/private only.

## Provenance
AI-assisted starter project for learning and portfolio development. Review, run, modify and understand the implementation before claiming personal accomplishments. See docs/validation.md for actual checks performed.
