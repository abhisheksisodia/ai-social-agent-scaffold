.PHONY: install dev test lint db-up db-down

install:
	pip install -e ".[dev]"

dev:
	uvicorn src.social_agent.main:app --reload --port 8080

test:
	pytest tests/ -v

lint:
	ruff check src/ tests/

db-up:
	docker run -d --name social-agent-pg \
	  -e POSTGRES_PASSWORD=postgres \
	  -p 5432:5432 postgres:15

db-down:
	docker rm -f social-agent-pg
