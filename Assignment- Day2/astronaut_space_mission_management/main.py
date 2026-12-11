from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from database.database import Base, engine, get_db
from models.model import AstronautMission
from schemas.schema import RecordCreate, RecordResponse, RecordUpdate
from services import service

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Astronaut Space Mission Management System")


@app.post("/missions", response_model=RecordResponse, status_code=201)
def create_mission(data: RecordCreate, db: Session = Depends(get_db)):
    return service.create_record(db, data)


@app.get("/missions", response_model=list[RecordResponse])
def get_all_missions(db: Session = Depends(get_db)):
    return service.get_all_records(db)


@app.get("/missions/{record_id}", response_model=RecordResponse)
def get_mission(record_id: int, db: Session = Depends(get_db)):
    return service.get_record_by_id(db, record_id)


@app.put("/missions/{record_id}", response_model=RecordResponse)
def update_mission(record_id: int, data: RecordUpdate, db: Session = Depends(get_db)):
    return service.update_record(db, record_id, data)


@app.delete("/missions/{record_id}")
def delete_mission(record_id: int, db: Session = Depends(get_db)):
    return service.delete_record(db, record_id)


@app.get("/missions/active", response_model=list[RecordResponse])
def get_active_missions(db: Session = Depends(get_db)):
    return service.get_active_missions(db)
