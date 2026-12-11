from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from database.database import Base, engine, get_db
from models.model import EmployeeLeave
from schemas.schema import RecordCreate, RecordResponse, RecordUpdate
from services import service

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee Leave Policy Management System")


@app.post("/leaves", response_model=RecordResponse, status_code=201)
def create_leave(data: RecordCreate, db: Session = Depends(get_db)):
    return service.create_record(db, data)


@app.get("/leaves", response_model=list[RecordResponse])
def get_all_leaves(db: Session = Depends(get_db)):
    return service.get_all_records(db)


@app.get("/leaves/{record_id}", response_model=RecordResponse)
def get_leave(record_id: int, db: Session = Depends(get_db)):
    return service.get_record_by_id(db, record_id)


@app.put("/leaves/{record_id}", response_model=RecordResponse)
def update_leave(record_id: int, data: RecordUpdate, db: Session = Depends(get_db)):
    return service.update_record(db, record_id, data)


@app.delete("/leaves/{record_id}")
def delete_leave(record_id: int, db: Session = Depends(get_db)):
    return service.delete_record(db, record_id)


@app.get("/leaves/pending", response_model=list[RecordResponse])
def get_pending_leaves(db: Session = Depends(get_db)):
    return service.get_pending_leaves(db)
