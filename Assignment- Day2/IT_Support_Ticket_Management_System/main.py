import os
from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database.db_connection import Base, engine, get_db
from models.ticket_model import SupportTicket
from schema.ticket_schema import TicketCreate, TicketStatusUpdate, TicketResponse
from services import ticket_service

load_dotenv()
Base.metadata.create_all(bind=engine)

app = FastAPI(title=os.getenv("APP_NAME", "IT Support Ticket Management System"))


@app.post("/tickets", response_model=TicketResponse, status_code=201)
def create_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):
    return ticket_service.create_ticket(db, ticket)


@app.get("/tickets", response_model=list[TicketResponse])
def get_all_tickets(db: Session = Depends(get_db)):
    return ticket_service.get_all_tickets(db)


@app.get("/tickets/priority/high", response_model=list[TicketResponse])
def get_high_priority_tickets(db: Session = Depends(get_db)):
    return ticket_service.get_high_priority_tickets(db)


@app.get("/tickets/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    record = ticket_service.get_ticket_by_id(db, ticket_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return record


@app.put("/tickets/{ticket_id}", response_model=TicketResponse)
def update_ticket(
    ticket_id: int,
    ticket: TicketStatusUpdate,
    db: Session = Depends(get_db)
):
    record = ticket_service.update_ticket_status(db, ticket_id, ticket)
    if record is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return record


@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    deleted = ticket_service.delete_ticket(db, ticket_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return {"message": "Ticket deleted successfully"}
