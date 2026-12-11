# Employee Feedback Management System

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
| POST | `/feedback` | Create feedback |
| GET | `/feedback` | Get all feedback |
| GET | `/feedback/{feedback_id}` | Get feedback by ID |
| PUT | `/feedback/{feedback_id}` | Update rating and comments |
| DELETE | `/feedback/{feedback_id}` | Delete feedback |
| GET | `/feedback/department/{department}` | Filter by department |

Rating must be from 1 to 5. A missing feedback ID returns HTTP 404.

Example request:

```json
{
  "employee_name": "Aman Sharma",
  "department": "IT",
  "feedback_category": "Training",
  "rating": 5,
  "comments": "The session was useful."
}
```

`email-validator` is included through Pydantic's email extra for projects that need Pydantic email fields. The supplied problem statement does not define an email field, so the requested database fields have been kept unchanged.
