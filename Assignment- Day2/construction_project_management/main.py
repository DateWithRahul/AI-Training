from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from database.database import Base, engine, get_db
from models.model import ConstructionProject
from schemas.schema import RecordCreate, RecordResponse, RecordUpdate
from services import service

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Construction Project Management System")


@app.post("/projects", response_model=RecordResponse, status_code=201)
def create_project(data: RecordCreate, db: Session = Depends(get_db)):
    return service.create_record(db, data)


@app.get("/projects", response_model=list[RecordResponse])
def get_all_projects(db: Session = Depends(get_db)):
    return service.get_all_records(db)


@app.get("/projects/{record_id}", response_model=RecordResponse)
def get_project(record_id: int, db: Session = Depends(get_db)):
    return service.get_record_by_id(db, record_id)


@app.put("/projects/{record_id}", response_model=RecordResponse)
def update_project(record_id: int, data: RecordUpdate, db: Session = Depends(get_db)):
    return service.update_record(db, record_id, data)


@app.delete("/projects/{record_id}")
def delete_project(record_id: int, db: Session = Depends(get_db)):
    return service.delete_record(db, record_id)


@app.get("/projects/below-50", response_model=list[RecordResponse])
def get_projects_below_50(db: Session = Depends(get_db)):
    return service.get_projects_below_50(db)
