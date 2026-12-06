# Social Media FastAPI

A RESTful social media API built with FastAPI, SQLAlchemy, PostgreSQL, Alembic, JWT authentication, and Docker.

## Features

- User registration and login
- JWT bearer authentication
- Create, read, update, and delete posts
- Search, pagination, and vote counts for posts
- Add or remove votes on posts
- PostgreSQL persistence
- Database migrations with Alembic
- Docker and Docker Compose support
- Automated tests through pytest and GitHub Actions

## Tech Stack

- Python 3.14
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- Pydantic Settings
- python-jose
- Passlib
- pytest
- Docker

## API Endpoints

| Method | Endpoint | Authentication | Description |
|---|---|---|---|
| `GET` | `/` | No | Health/message endpoint |
| `POST` | `/users/` | No | Register a user |
| `GET` | `/users/{id}` | No | Get a user |
| `POST` | `/login` | No | Log in and receive a JWT |
| `GET` | `/posts/` | Yes | List posts with pagination and search |
| `POST` | `/posts/` | Yes | Create a post |
| `GET` | `/posts/{id}` | Yes | Get a post |
| `PUT` | `/posts/{id}` | Yes | Update a post owned by the current user |
| `DELETE` | `/posts/{id}` | Yes | Delete a post owned by the current user |
| `POST` | `/vote/` | Yes | Add or remove a vote |

Interactive API documentation is available at:

- Swagger UI: `http://localhost:8001/docs`
- ReDoc: `http://localhost:8001/redoc`

## Environment Variables

Create a `.env` file in the project root:

```dotenv
DATABASE_HOSTNAME=127.0.0.1
DATABASE_PORT=5432
DATABASE_PASSWORD=postgres
DATABASE_NAME=fastAPI
DATABASE_USERNAME=postgres
SECRET_KEY=replace-with-a-long-random-secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

TESTING_DATABASE_HOSTNAME=127.0.0.1
TESTING_DATABASE_PORT=5432
TESTING_DATABASE_PASSWORD=postgres
TESTING_DATABASE_NAME=fastapi_test
TESTING_DATABASE_USERNAME=postgres
TESTING_SECRET_KEY=replace-with-a-test-secret
TESTING_ALGORITHM=HS256
TESTING_ACCESS_TOKEN_EXPIRE_MINUTES=30
```

`SECRET_KEY` is required. The database and testing settings have local defaults and can be overridden with environment variables.
When `DATABASE_URL` is set, the app uses it instead of the individual `DATABASE_*` connection fields. Neon setup writes this URL to `.env`.
For Neon migrations, set `DATABASE_URL_UNPOOLED` to the direct (non-pooled) connection string; the application continues to use the pooled `DATABASE_URL`.

## Run Locally

### Prerequisites

- Python 3.14
- PostgreSQL

### Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Make sure PostgreSQL is running and the values in `.env` match your database. Start the API:

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

The API will be available at `http://localhost:8001`.

## Run with Docker Compose

```powershell
docker compose up --build
```

Stop the services:

```powershell
docker compose down
```

To remove the PostgreSQL volume as well:

```powershell
docker compose down -v
```

## Deploy to Render with Neon

The `render.yaml` Blueprint deploys the API in Frankfurt, close to the linked Neon project. It uses Neon for PostgreSQL and does not create a separate Render database.

1. Push this repository to GitHub and open [Render Blueprints](https://dashboard.render.com/blueprints).
2. Connect this repository and deploy the `render.yaml` Blueprint.
3. When prompted, set `DATABASE_URL` to Neon's pooled connection string and `DATABASE_URL_UNPOOLED` to its direct connection string. Keep both values private; Render stores them as service environment variables.
4. Render applies Alembic migrations before starting the API. After deploy, open the service URL and `/docs`.

## Database Migrations

Create a migration after changing SQLAlchemy models:

```powershell
alembic revision --autogenerate -m "describe the change"
```

Apply migrations:

```powershell
alembic upgrade head
```

## Run Tests

The tests use the testing database variables from `.env`. Create a PostgreSQL database for testing before running the suite.

```powershell
pytest
```

## Authentication

Login uses an OAuth2 password form. Send the registered email as `username` and the password as `password`:

```powershell
$body = @{
    username = "user@example.com"
    password = "password"
}

Invoke-RestMethod -Method Post -Uri "http://localhost:8001/login" -Body $body -ContentType "application/x-www-form-urlencoded"
```

For protected endpoints, send the returned token:

```text
Authorization: Bearer <access_token>
```

## CI

The GitHub Actions workflow in `.github/workflows/build-deploy.yml` runs on pushes and pull requests. It starts a PostgreSQL 16 service, sets test environment variables, installs dependencies, and runs `pytest`.
