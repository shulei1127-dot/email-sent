.PHONY: up down logs ps backend frontend worker

up:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f

ps:
	docker compose ps

backend:
	cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

frontend:
	cd frontend && npm run dev

worker:
	cd backend && celery -A app.tasks.celery_app.celery_app worker --loglevel=INFO
