# Astronaut Space Mission Management System

Simple modular REST API using Python, FastAPI, SQLAlchemy, Pydantic and SQLite.

## Install and run

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs to test the API.

## Endpoints

- `POST /missions` - create a record
- `GET /missions` - list all records
- `GET /missions/{record_id}` - get one record
- `PUT /missions/{record_id}` - update a record (send all fields)
- `DELETE /missions/{record_id}` - delete a record
- `GET /missions/active` - Retrieve all Active missions.

The SQLite database is created automatically when the app starts.
Edit `.env` to change the database URL.
