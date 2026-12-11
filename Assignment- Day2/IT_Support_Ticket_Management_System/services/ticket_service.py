from sqlalchemy.orm import Session
from models.ticket_model import SupportTicket
from schema.ticket_schema import TicketCreate, TicketStatusUpdate


def create_ticket(db: Session, ticket: TicketCreate):
    record = SupportTicket(**ticket.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_all_tickets(db: Session):
    return db.query(SupportTicket).all()


def get_ticket_by_id(db: Session, ticket_id: int):
    return db.query(SupportTicket).filter(
        SupportTicket.ticket_id == ticket_id
    ).first()


def get_high_priority_tickets(db: Session):
    return db.query(SupportTicket).filter(
        SupportTicket.priority == "High"
    ).all()


def update_ticket_status(db: Session, ticket_id: int, ticket: TicketStatusUpdate):
    record = get_ticket_by_id(db, ticket_id)
    if record is None:
        return None

    record.status = ticket.status
    db.commit()
    db.refresh(record)
    return record


def delete_ticket(db: Session, ticket_id: int):
    record = get_ticket_by_id(db, ticket_id)
    if record is None:
        return False

    db.delete(record)
    db.commit()
    return True
