# IT Support Ticket Management System

REST API using FastAPI, SQLAlchemy, Pydantic, python-dotenv and SQLite.

## Run on Windows

```powershell
py -3.11 -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs.

## Project structure

- `main.py` - starts the FastAPI application and defines API routes.
- `models/` - SQLAlchemy database model.
- `database/` - database connection and session.
- `schema/` - Pydantic request and response schemas.
- `services/` - database CRUD operations.
- `.env` - application and database configuration.
- `requirements.txt` - Python dependencies.

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/tickets` | Create a ticket |
| GET | `/tickets` | Get all tickets |
| GET | `/tickets/{ticket_id}` | Get ticket by ID |
| PUT | `/tickets/{ticket_id}` | Update ticket status |
| DELETE | `/tickets/{ticket_id}` | Delete a ticket |
| GET | `/tickets/priority/high` | Get High-priority tickets |

Priority must be `Low`, `Medium` or `High`. Status must be `Open`, `In Progress` or `Resolved`. A missing ticket ID returns HTTP 404.

Example request:

```json
{
  "employee_name": "Aman Sharma",
  "issue_category": "Network",
  "description": "Unable to connect to office Wi-Fi.",
  "priority": "High",
  "status": "Open"
}
```

`email-validator` is included through Pydantic's email extra for projects that need Pydantic email fields. The supplied problem statement does not define an email field, so the requested database fields have been kept unchanged.
