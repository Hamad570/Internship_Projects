# Task CRUD API with PostgreSQL & Docker Compose

A Task Management REST API and interface built with **Django REST Framework (DRF)**, containerized with **Docker**, and backed by a **PostgreSQL** database service running in Docker Compose. 

This project transitions database storage from a single local file to a containerized PostgreSQL database server with persistent volume storage, allowing the entire application and database stack to be launched with a single command.

---

## 🚀 Quick Start (One Command)

Clone the repository, create your `.env` file, and start the complete containerized stack:

```bash
# 1. Copy the example environment variables
cp .env.example .env

# 2. Build and start all containers (API + PostgreSQL DB)
docker compose up --build
  
# Environment Configuration
DEBUG=True
SECRET_KEY=django-insecure-flyrank-crud-secret-key
DATABASE_URL=postgres://postgres:dev@db:5432/tasks

Why PostgreSQL & Docker?Containerized Consistency: Docker ensures identical development and deployment environments across all machines without manual dependency or database installation.  Enterprise Storage: PostgreSQL provides a production-grade relational database engine that runs independently from the web application process.  Volume Persistence: Data is stored in a named Docker volume (taskdata), ensuring records survive container restarts, rebuilds, and docker compose down commands.  Service Orchestration: Docker Compose coordinates startup ordering via container health checks so the Django API only boots after PostgreSQL is fully ready.  🗄️ Database Details & SchemaService Name: db (image: postgres:15-alpine).  Persistent Volume: taskdata mounted at /var/lib/postgresql/data.  Auto-Seeding: On startup, migrations create the table automatically and seed exactly 3 default tasks if the database is empty (COUNT == 0).  Table Schema: tasks  ColumnTypeConstraintsDescriptionidSERIAL / INTEGERPRIMARY KEYAuto-incrementing unique task ID  titleTEXT / VARCHAR(255)NOT NULLDescription / task title  doneBOOLEANDEFAULT FALSETask completion status  🔌 API Endpoints SpecificationAll endpoints validate payloads and enforce parameterized SQL queries to eliminate SQL injection vulnerabilities.  MethodEndpointDescriptionStatus CodeError CodesGET/tasks/Retrieve all tasks  200 OK  -GET/tasks/<id>/Retrieve single task by ID  200 OK  404 Not Found  POST/tasks/Create task ({"title": "..."})  201 Created  400 Bad Request  PUT/tasks/<id>/Update task title and status  200 OK  400 Bad Request, 404 Not Found  DELETE/tasks/<id>/Permanently delete a task  204 No Content  404 Not Found  Query FiltersGET /tasks/?search=assignment — Filter tasks by title keyword matching (WHERE title ILIKE %...%).  GET /tasks/?done=true — Filter tasks by completion state (WHERE done = true).  📡 Live Endpoint Verification (curl -i)Example verification of GET /tasks/ against the running containerized stack:  Bashcurl -i [http://127.0.0.1:8000/tasks/](http://127.0.0.1:8000/tasks/)
HTTPHTTP/1.1 200 OK
Date: Wed, 19 Aug 2026 12:00:00 GMT
Server: WSGIServer/0.2 CPython/3.11.8
Content-Type: application/json
Vary: Accept, Cookie
Allow: GET, POST, HEAD, OPTIONS
X-Frame-Options: DENY
Content-Length: 268
X-Content-Type-Options: nosniff
Referrer-Policy: same-origin
Cross-Origin-Opener-Policy: same-origin

[
  {"id":1,"title":"Complete Week 3 backend assignment","done":false},
  {"id":2,"title":"Review SQLite database structure","done":true},
  {"id":3,"title":"Test all CRUD endpoints with curl","done":false}
]


Key Differences & Code Review:Database Healthchecks: The AI initially used a basic depends_on: [db] which created race conditions during migration execution. The manual implementation added an explicit PostgreSQL healthcheck (pg_isready) with condition: service_healthy so Django waits until Postgres accepts connections.  Network Hostnames: The AI initially pointed .env to localhost:5432, breaking connectivity inside the container network. The manual stack correctly maps .env.example and compose.yaml to the container service name db.  Input Validation: The AI omitted empty-string validation. The manual version includes serializer validation to reject whitespace-only payloads with HTTP 