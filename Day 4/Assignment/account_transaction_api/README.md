# Account Transaction Api

Beginner-friendly FastAPI project using Python, PyMySQL and MySQL.

## Run in VS Code
1. Create a virtual environment: `python -m venv venv`
2. Activate it in your terminal.
3. Install dependencies: `pip install -r requirements.txt`
4. Execute `database.sql` in MySQL Workbench.
5. Update `.env` with your MySQL password.
6. Start: `uvicorn main:app --reload`
7. Test endpoints at `http://127.0.0.1:8000/docs`.

The implementation uses PyMySQL and direct SQL queries (no SQLAlchemy). Sample data is fictional.
