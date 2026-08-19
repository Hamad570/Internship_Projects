# Task CRUD API with SQLite Persistence

A Task Management REST API and interface built with **Django REST Framework (DRF)** and backed by a persistent **SQLite (`tasks.db`)** database. This project replaces an in-memory CRUD storage layer with persistent SQLite storage so that data survives server restarts while keeping the identical API contract.

---

## 🚀 Quick Start (One Command)

Clone the repository and start the server with zero manual database setup:

```bash
# 1. Install dependencies
pip install django djangorestframework

# 2. Run migrations and start server (Tasks table & 3 seeds created automatically)
python manage.py migrate && python manage.py runserver

## 📌 Why SQLite Was Chosen
* **Zero Configuration:** SQLite is serverless and requires no standalone server daemon, installation, or user account setup.
* **Single-File Storage:** The entire database resides in a single portable file (`tasks.db`).
* **Persistence:** Data survives application restarts and crashes because it is committed directly to disk rather than stored in transient memory.
* **ACID Compliant:** Supports atomic and reliable transactions across all CRUD operations.

---

## 🗄️ Database Details & Schema
* **Database File:** `tasks.db` (auto-created on first run).
* **Auto-Seeding:** On initial setup, the database checks if the table is empty (`COUNT == 0`) and seeds exactly 3 default tasks without duplicating them on restarts.

### Table Schema: `tasks`

| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT | Unique task identifier |
| `title` | TEXT / VARCHAR(255) | NOT NULL | Task description |
| `done` | BOOLEAN / INTEGER | DEFAULT 0 | Completion status (`0` or `1`) |

---

## 🔌 API Endpoints Specification
All endpoints enforce parameterized SQL queries to prevent SQL injection vulnerabilities.

| Method | Endpoint | Description | Status Code | Error Codes |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/tasks/` | Fetch all tasks | `200 OK` | - |
| `GET` | `/tasks/<id>/` | Fetch a single task by ID[cite: 1] | `200 OK`[cite: 1] | `404 Not Found`[cite: 1] |
| `POST` | `/tasks/` | Create a task (`{"title": "..."}`)[cite: 1] | `201 Created`[cite: 1] | `400 Bad Request`[cite: 1] |
| `PUT` | `/tasks/<id>/` | Update task title / completion status[cite: 1] | `200 OK`[cite: 1] | `400 Bad Request`, `404 Not Found`[cite: 1] |
| `DELETE` | `/tasks/<id>/` | Delete a task permanently[cite: 1] | `204 No Content`[cite: 1] | `404 Not Found`[cite: 1] |

### Query Filters
* `GET /tasks/?search=term` — Filter tasks by keyword matching[cite: 1].
* `GET /tasks/?done=true` — Filter tasks by completion state (`WHERE done = 1`)[cite: 1].

---

## 🛠️ Stage 4: Manual SQL Exploration
Direct database inspection was performed using **DB Browser for SQLite**[cite: 1]:

### Example Query Executed[cite: 1]:
```sql
SELECT * FROM tasks WHERE done = 1;