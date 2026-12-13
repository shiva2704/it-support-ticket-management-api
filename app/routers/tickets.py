from fastapi import (
     APIRouter,
     Depends,
     HTTPException,
     Query,
     status as http_status
)

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from typing import Literal

from app import crud
from app.database import get_db
from app.schemas import (
     TicketCreate,
     TicketResponse,
     TicketPatch,
     TicketUpdate
)

router = APIRouter(
     prefix="/tickets",
     tags=["Tickets"]
)

@router.post(
     "",
     response_model=TicketResponse,
     status_code=http_status.HTTP_201_CREATED
)

def create_ticket_endpoint(
     ticket_data: TicketCreate,
     db: Session = Depends(get_db)
):
     try:
          ticket = crud.create_ticket(db, ticket_data)

          if ticket is None:
               raise HTTPException(
                    status_code=http_status.HTTP_404_NOT_FOUND,
                    detail="Requester employee not found"
               )
          return ticket
     except IntegrityError as error:
          raise HTTPException(
               status_code=http_status.HTTP_409_CONFLICT,
               detail="Ticket conflicts with an existing database constraint."
          ) from error

@router.get(
     "",
     response_model=list[TicketResponse]
)
def read_tickets(
     status: Literal[
               "Open",
               "In Progress",
               "Resolved",
               "Closed"
          ] | None = Query(default=None),

          priority: Literal[
               "Low",
               "Medium",
               "High"
          ] | None = Query(default=None),

          requester_id: int | None = Query(default=None, gt=0),
          skip: int = Query(default=0, ge=0),
          limit: int = Query(default=100, ge=1, le=100),
          db: Session = Depends(get_db)
):
     tickets = crud.get_tickets(
          db,
          status=status,
          priority=priority,
          requester_id=requester_id,
          skip=skip,
          limit=limit
     )

     return tickets

@router.get(
     "/{ticket_id}",
     response_model=TicketResponse
)
def read_ticket(
     ticket_id: int,
     db: Session = Depends(get_db)
):
     ticket = crud.get_ticket(db, ticket_id)
     if ticket is None:
          raise HTTPException(
               status_code=http_status.HTTP_404_NOT_FOUND,
               detail="Ticket not found"
          )
     return ticket

@router.put(
     "/{ticket_id}",
     response_model=TicketResponse
)
def replace_ticket(
     ticket_id: int,
     ticket_data: TicketUpdate,
     db: Session = Depends(get_db)
):
     ticket = crud.get_ticket(db, ticket_id)

     if ticket is None:
          raise HTTPException(
               status_code=http_status.HTTP_404_NOT_FOUND,
               detail="Ticket not found"
          )
     updated_ticket = crud.update_ticket(
          db,
          ticket,
          ticket_data.model_dump()
     )
     return updated_ticket

@router.patch(
     "/{ticket_id}",
     response_model=TicketResponse
)
def partially_update_ticket(
     ticket_id: int,
     ticket_data: TicketPatch,
     db: Session = Depends(get_db)
):
     ticket = crud.get_ticket(db, ticket_id)

     if ticket is None:
          raise HTTPException(
               status_code=http_status.HTTP_404_NOT_FOUND,
               detail="Ticket not found"
          )

     update_data = ticket_data.model_dump(
          exclude_unset=True
     )

     if not update_data:
          raise HTTPException(
               status_code=http_status.HTTP_422_UNPROCESSABLE_CONTENT,
               detail="Provide atleast one field to update"
          )
     if any(value is None for value in update_data.values()):
          raise HTTPException(
               status_code=http_status.HTTP_422_UNPROCESSABLE_CONTENT,
               detail="Ticket fields cannot be null"
          )
     updated_ticket = crud.update_ticket(
          db,
          ticket,
          update_data
     )

     return updated_ticket

@router.delete(
     "/{ticket_id}",
     status_code=http_status.HTTP_204_NO_CONTENT
)
def remove_ticket(
     ticket_id: int,
     db: Session = Depends(get_db)
):
     ticket = crud.get_ticket(db, ticket_id)

     if ticket is None:
          raise HTTPException(
               status_code=http_status.HTTP_404_NOT_FOUND,
               detail="Ticket not found"
          )

     crud.delete_ticket(db, ticket)

     return None
