# Financial Document Analyzer

## Project Overview
AI-powered analysis of corporate reports, financial statements, and investment documents using CrewAI.

## Getting Started

### Install Required Libraries
```sh
pip install -r requirements.txt
```

### Sample Document
The system analyzes financial documents like Tesla's Q2 2025 financial update.

**To add Tesla's financial document:**
1. Download the Tesla Q2 2025 update from: https://www.tesla.com/sites/default/files/downloads/TSLA-Q2-2025-Update.pdf
2. Save it as `data/sample.pdf` in the project directory
3. Or upload any financial PDF through the API endpoint

**Note:** Ensure the file exists at `data/sample.pdf` or use the API to upload.

# You're All Set!
This codebase has been cleaned up and stabilized.

## Debugging Instructions

1. Identify issues in the code and expected behavior.
2. Apply fixes.
3. Test the project.
4. Iterate.

## Expected Features
- Upload financial documents (PDF format)
- AI-powered financial analysis
- Investment recommendations
- Risk assessment
- Market insights

## What Was Broken and How It Was Fixed

1. agents.py
   - Removed undefined `llm` reference causing runtime failure.
   - Replaced unsafe/inefficient prompts with factual, compliance-conscious goals and backstories.
   - Fixed `tool` → `tools` argument and provided actual tools (`FinancialDocumentTool.read_data_tool`, `search_tool`).
   - Tuned `max_iter`/`max_rpm`, and disabled unnecessary delegation.

2. tools.py
   - Replaced broken custom PDF loader with `PdfReaderTool` from `crewai_tools`.
   - Converted async methods to simple synchronous call signatures compatible with our usage.
   - Added input validation and light whitespace normalization.

3. task.py
   - Rewrote hallucination-prone prompts to be factual, cited, and non-advisory.
   - Assigned `verifier` for validation, added `search_tool` where appropriate.

4. main.py
   - Avoided function name shadowing with Task by renaming route handler.
   - Passed `file_path` into crew context; preserved endpoint behavior.

5. README.md
   - Fixed install command, clarified sample file usage, corrected typos.

## Setup

1) Python environment (PowerShell on Windows)
- `python -m venv .venv`
- `.\.venv\Scripts\Activate.ps1`

2) Install dependencies
- `pip install -r requirements.txt`

3) Environment variables
- Create a `.env` in the project root (optional but recommended):
  - `SERPER_API_KEY=your_serper_key_here`

4) Sample data
- Place a PDF at `data/sample.pdf` or prepare to upload via API.

## Run

- `python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000`

Health check:
- GET `http://localhost:8000/`

Open API docs:
- `http://localhost:8000/docs`

## API Documentation

### GET /
- Health check. Returns service status JSON.

### POST /analyze
- Multipart form upload of a PDF and optional query.
- Form fields:
  - `file` (required): PDF file
  - `query` (optional): analysis instruction. Default: "Analyze this financial document for investment insights".
- Response:
  - `{ status, query, analysis, file_processed }`

Example (PowerShell):
```
curl -Method POST -Uri http://localhost:8000/analyze -Form @{ file=@".\data\sample.pdf"; query="Analyze this financial document" }
```

## Notes
- If `SERPER_API_KEY` is not set, web search may be limited; PDF parsing still works.

## Bonus: Queue Worker Model (Optional)

Goal: handle concurrent, long-running analyses asynchronously via a queue.

Suggested stack:
- Redis + Celery workers

High-level steps (already implemented):
1) Install extras: `pip install -r requirements.txt`
2) Run Redis locally (e.g., Docker): `docker run -p 6379:6379 redis:7`
3) Start worker: `celery -A worker.app worker --loglevel=INFO`
4) Enqueue via API: `POST /enqueue` with PDF and optional query
5) Poll result: `GET /result/{analysis_id}`

## Bonus: Database Integration (Optional)

Goal: persist uploaded files metadata and analysis results.

Suggested stack:
- SQLite (local dev) or Postgres (production) via SQLAlchemy

High-level steps (already implemented):
1) Uses SQLite by default (`sqlite:///./analyzer.db`). Override with `ANALYZER_DB_URL`.
2) Creates `analyses` table on first run.
3) `/enqueue` inserts a queued row; worker updates status/results.
4) `/result/{analysis_id}` returns the record.

These enhancements are optional and not required for basic functionality.
