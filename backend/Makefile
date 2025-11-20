# backend/Makefile
.PHONY: setup run test lint

setup:
\tpython -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

run:
\t. .venv/bin/activate && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

test:
\t. .venv/bin/activate && pytest -q

lint:
\trufflehog . || true
