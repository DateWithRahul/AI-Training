from sqlalchemy import create_engine 
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base

from config.settings import(
    DB_HOST,
    DB_PORT,
    DB_USER,
    DB_PASSWORD,
    DB_NAME
)

# CREATE DATABASE CONNECTION URL

DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME

)

# create database engine
engine = create_engine(
    DATABASE_URL
)

# create database session
SessionLocal = sessionmaker(
    bind = engine,
    autocommit = False,
    autoflush = False
)

# Base class for declarative modelss

Base = declarative_base()


# Provide a database session to the application

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
