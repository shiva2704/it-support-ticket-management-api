from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import User, Ticket
from app.schemas import UserCreate, TicketCreate

def create_user(db: Session, user_data: UserCreate):
     user_details = user_data.model_dump()
     new_user = User(**user_details)
     db.add(new_user)
     try:
          db.commit()
          db.refresh(new_user)
     except Exception:
          db.rollback()
          raise
     return new_user

def get_user(db:Session, user_id:int):
     statement = select(User).where(User.id == user_id)
     return db.scalar(statement)

def get_users(db:Session, skip:int = 0, limit = 100):
     statement = (
          select(User).
          offset(skip).
          limit(limit)
     )
     return db.scalars(statement).all()

def create_ticket(db: Session, ticket_data: TicketCreate):
     requester = db.get(User, ticket_data.requester_id)
     if requester is None:
          return None
     ticket_details = ticket_data.model_dump()
     new_ticket = Ticket(**ticket_details)
     try:
          db.add(new_ticket)
          db.commit()
          db.refresh(new_ticket)
     except Exception:
          db.rollback()
          raise
     return new_ticket

def get_ticket(db: Session, ticket_id: int):
     statement = select(Ticket).where(
          Ticket.id == ticket_id
     )
     return db.scalar(statement)

def get_tickets(
          db: Session,
          status: str | None = None,
          priority: str | None = None,
          requester_id: int | None = None,
          skip: int = 0,
          limit: int = 100
):
     statement = select(Ticket)

     if status is not None:
          statement = statement.where(
               Ticket.status == status
          )

     if priority is not None:
          statement = statement.where(
               Ticket.priority == priority
          )

     if requester_id is not None:
          statement = statement.where(
               Ticket.requester_id == requester_id
          )

     statement = (
          statement
          .order_by(Ticket.created_at.desc())
          .offset(skip)
          .limit(limit)
     )

     return db.scalars(statement).all()

def update_ticket(
          db: Session,
          ticket: Ticket,
          update_data: dict
):
     for field, value in update_data.items():
          setattr(ticket, field, value)

     try:
          db.commit()
          db.refresh(ticket)
     except Exception:
          db.rollback()
          raise

     return ticket

def delete_ticket(db: Session, ticket: Ticket):
     try:
          db.delete(ticket)
          db.commit()
     except Exception:
          db.rollback()
          raise
     return True