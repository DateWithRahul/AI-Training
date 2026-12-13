import os
import pymysql 
from pymysql.cursors import DictCursor 
from dotenv import load_dotenv 

# load variables from .env

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "Employee_Management_API")

def get_db_connection():
    """ Creates and returns a MySQL connection returning rows as dictionaries."""
    return pymysql.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "root"),
        database=os.getenv("DB_NAME", "employee_db"),
        cursorclass=DictCursor,
        autocommit=False

    )