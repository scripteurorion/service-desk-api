# service-desk-api

# IT Service Desk API

A backend REST API to manage IT support: clients, users, equipment and support tickets, with role-based access control.

> **Status:** work in progress. Foundation in place (configuration, database connection, health checks). Features are added step by step.

## Tech stack

- **Language:** Python 3.11+
- **API framework:** FastAPI (served by Uvicorn)
- **Database:** PostgreSQL 16 (via Docker Compose)
- **ORM and driver:** SQLAlchemy 2.0, psycopg 3
- **Configuration:** pydantic-settings (`.env` file)
- **Planned:** Alembic (migrations), pytest (tests), JWT authentication, full Docker Compose setup

## Project structure

```
servicedesk-api/
├── app/
│   ├── core/        # configuration and database setup
│   ├── models/      # SQLAlchemy models (database tables)
│   ├── schemas/     # Pydantic schemas (API input and output)
│   ├── routers/     # HTTP routes
│   ├── services/    # business logic
│   └── main.py      # FastAPI application entry point
├── tests/           # automated tests
├── docker-compose.yml
├── .env.example     # template for local configuration
└── README.md
```

## Architecture

The code is organized in layers, each with a single responsibility:

| Layer    | Folder      | Responsibility                                   |
| -------- | ----------- | ------------------------------------------------ |
| Routes   | `routers/`  | Receive HTTP requests and return responses       |
| Schemas  | `schemas/`  | Validate the shape of incoming and outgoing data |
| Services | `services/` | Apply business rules                             |
| Models   | `models/`   | Describe the database tables                     |

## Getting started

### Prerequisites

- Python 3.11 or newer
- Docker and Docker Compose

### Installation

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Windows (Git Bash): source .venv/Scripts/activate
   ```

2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start PostgreSQL:

   ```bash
   docker compose up -d
   ```

4. Create your local configuration from the template and adapt the values:

   ```bash
   cp .env.example .env
   ```

5. Run the API (from the project root):

   ```bash
   uvicorn app.main:app --reload
   ```

The interactive API documentation is then available at <http://127.0.0.1:8000/docs>.

## Configuration

Settings are read from the `.env` file (never committed to Git).

| Variable       | Description                                | Example                                                     |
| -------------- | ------------------------------------------ | ----------------------------------------------------------- |
| `DATABASE_URL` | SQLAlchemy connection URL                  | `postgresql+psycopg://USER:PASSWORD@localhost:5433/DB_NAME` |
| `ECHO_SQL`     | Log every SQL statement (development only) | `false`                                                     |

PostgreSQL runs in Docker and is exposed on port **5433** to avoid conflicts with a local PostgreSQL on 5432.

## Health checks

| Endpoint         | Purpose                        |
| ---------------- | ------------------------------ |
| `GET /health`    | The API is running             |
| `GET /health/db` | The API can reach the database |

## Roadmap

- [x] Project structure, configuration and database connection
- [ ] Models: Client, User, Equipment, Ticket
- [ ] Database migrations (Alembic)
- [ ] CRUD endpoints with pagination and filters
- [ ] Ticket workflow and business rules
- [ ] Authentication (JWT) and role-based permissions
- [ ] Automated tests (pytest)
- [ ] Docker Compose for the full stack
- [ ] API documentation and demo data
