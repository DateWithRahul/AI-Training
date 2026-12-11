# Construction Project Management System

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

- `POST /projects` - create a record
- `GET /projects` - list all records
- `GET /projects/{record_id}` - get one record
- `PUT /projects/{record_id}` - update a record (send all fields)
- `DELETE /projects/{record_id}` - delete a record
- `GET /projects/below-50` - Retrieve projects with completion below 50%.

The SQLite database is created automatically when the app starts.
Edit `.env` to change the database URL.
