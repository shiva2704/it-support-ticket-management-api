from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.schemas import UserCreate, UserResponse

router = APIRouter(
     prefix="/users",
     tags=["Users"]
)

@router.post(
     "",
     response_model=UserResponse,
     status_code=status.HTTP_201_CREATED
)

def create_user_endpoint(
     user_data: UserCreate,
     db: Session = Depends(get_db)
):
     try:
          return crud.create_user(db, user_data)
     except IntegrityError as error:
          raise HTTPException(
               status_code=status.HTTP_409_CONFLICT,
               detail="An employee with this email already exists."
          ) from error

@router.get(
     "",
     response_model=list[UserResponse]
)

def read_users(
     skip: int = Query(default=0, ge=0),
     limit: int = Query(default=100, ge=1, le=100),
     db: Session = Depends(get_db)
):
     users=crud.get_users(
          db,
          skip=skip,
          limit=limit
     )
     return users

@router.get(
     "/{user_id}",
     response_model=UserResponse
)

def read_user(
     user_id:int,
     db: Session = Depends(get_db)
):
     user = crud.get_user(db, user_id)

     if user is None:
          raise HTTPException(
               status_code=status.HTTP_404_NOT_FOUND,
               detail="Employee not found"
          )
     return user