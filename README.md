# Agent Job Sprint

Backend service that accepts user questions and returns structured JSON results.

## Requirements

- Python 3.11+

## Quick start

```bash
# Create and activate a virtual environment
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

# Install dependencies
pip install -e ".[dev]"

# Copy environment template
copy .env.example .env   # Windows
# cp .env.example .env  # macOS / Linux

# Run the API
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open docs at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## API

### `GET /health`

Health check.

### `POST /questions`

Accepts a user question and returns a structured result.

**Request**

```json
{
  "question": "What is the capital of France?",
  "context": {"lang": "en"},
  "metadata": {"source": "web"}
}
```

**Response**

```json
{
  "request_id": "…",
  "status": "success",
  "question": "What is the capital of France?",
  "summary": "Received question: What is the capital of France?",
  "answers": [
    {"key": "echo", "value": "What is the capital of France?", "confidence": 1.0},
    {"key": "intent", "value": "general_question", "confidence": 0.5}
  ],
  "created_at": "2026-07-27T00:00:00+00:00",
  "metadata": {"source": "web"}
}
```

## Tests

```bash
pytest
```

## Project layout

```
agent-job-sprint/
├── app/
│   ├── __init__.py
│   ├── main.py       # FastAPI routes
│   ├── schemas.py    # Request / response models
│   └── config.py     # Settings from env
├── tests/
├── .env.example
├── .gitignore
├── README.md
└── pyproject.toml
```
