# Python Vibe Starter (FastAPI + CLI)

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
uvicorn src.app.main:app --reload  # http://127.0.0.1:8000
python -m src.cli hello --name kim
pytest
```

## Workflow
1) Open an Issue → 2) Create a branch → 3) Small PRs → 4) Review/Merge
