up:
	docker compose up -d --build
down:
	docker compose down
logs:
	docker compose logs -f
init:
	docker compose exec backendmake  init migrations
migrate:
	docker compose exec backend alembic revision --autogenerate -m "create users table"

upgrade:
	docker compose exec backend alembic upgrade head
db:
	docker compose exec postgres psql -U rag_user -d rag_db