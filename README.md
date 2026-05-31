# Weather Enrichment Service

A small full-stack service for adding cities and asynchronously enriching them with weather data.

## Stack

### Backend
- FastAPI
- SQLAlchemy
- PostgreSQL
- Celery
- Redis
- OpenWeather API integration

### Frontend
- Angular
- REST API integration

### Infra
- Docker
- Docker Compose

## Features

- Add a city by name.
- Store cities in PostgreSQL.
- Trigger asynchronous weather enrichment after city creation.
- Fetch weather data in the background via Celery.
- Save enriched weather fields such as temperature, humidity, and description.
- List cities with the latest saved weather data.
- Manually trigger a weather refresh for a city.
- Show loading and error states in the frontend.

## Architecture

- `api` — FastAPI application exposing REST endpoints.
- `worker` — Celery worker processing weather enrichment jobs.
- `db` — PostgreSQL database.
- `redis` — Celery broker.
- `frontend` — Angular application.

## API Endpoints

- `GET /cities` — list all cities with latest weather data.
- `POST /cities` — create a new city.
- `POST /cities/{city_id}/update` — trigger manual weather update.
- `GET /docs` — Swagger UI.

## Project Structure

```text
.
├── backend/
│   ├── app/
│   ├── tests/
│   ├── conftest.py
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml
└── README.md
```

## Environment Variables

Create a `.env` file in the project root.

```env
POSTGRES_DB=weatherdb
POSTGRES_USER=weatheruser
POSTGRES_PASSWORD=weatherpassword
DATABASE_URL=postgresql://weatheruser:weatherpassword@db:5432/weatherdb
REDIS_URL=redis://redis:6379/0
OPENWEATHER_API_KEY=your_api_key_here
```

## Run with Docker Compose

```bash
docker compose up -d --build
```

## Services

After startup, the services should be available at:

- Frontend: [http://localhost:4200](http://localhost:4200)
- Backend API: [http://localhost:8000](http://localhost:8000)
- Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)

## How it Works

1. A user adds a city from the Angular UI.
2. The backend stores the city in PostgreSQL.
3. A Celery task is triggered.
4. The worker fetches weather data from the external API.
5. The worker saves temperature, humidity, description, and update time.
6. The frontend can list cities and manually request a refresh.

## Running Tests

Backend tests use `pytest` and SQLite-based test isolation.

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install pytest
python -m pytest -q
```

## Notes

- The project is designed to run as a full Docker Compose stack.
- The backend uses Redis as the Celery broker.
- The frontend is intentionally simple and focused on required functionality.
- If the weather provider key is missing or limited, the integration behavior depends on the backend implementation.

## Demo Flow

- Open the frontend.
- Add a city, for example `Kyiv`.
- Wait for background enrichment or click the manual refresh button.
- Verify data in the UI or through Swagger.

## Test Coverage

Implemented backend tests cover:

- city creation
- city listing
- manual weather refresh trigger
- worker weather enrichment logic