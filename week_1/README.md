# First API

Django backend with two JSON endpoints.

## Endpoints
- `/api/hello/` — returns a hello message
- `/api/status/` — returns server status and current time

## How to run
1. python -m venv venv
2. venv\Scripts\activate
3. pip install -r requirements.txt
4. python manage.py migrate
5. python manage.py runserver