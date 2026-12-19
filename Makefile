.PHONY: up down status logs verify test lint

up:
	docker compose up -d --build --wait

down:
	docker compose down

status:
	docker compose ps

logs:
	docker compose logs -f --tail=100

verify:
	uv run python scripts/verify_setup.py

test:
	uv run pytest -q

lint:
	uv run ruff check .
