# Employee Leave Policy Management System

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

- `POST /leaves` - create a record
- `GET /leaves` - list all records
- `GET /leaves/{record_id}` - get one record
- `PUT /leaves/{record_id}` - update a record (send all fields)
- `DELETE /leaves/{record_id}` - delete a record
- `GET /leaves/pending` - Retrieve all Pending leave requests.

The SQLite database is created automatically when the app starts.
Edit `.env` to change the database URL.
