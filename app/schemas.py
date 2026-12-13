from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from typing import Literal


# Schema for User creation
class UserCreate(BaseModel):
     name: str = Field(min_length = 2, max_length = 1000)
     email: EmailStr
     department: str = Field(min_length = 2, max_length = 1000)

# Schema for returning User data
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    department: str
    created_at: datetime

    # Allows pydantic to read data from ORM objects
    model_config = ConfigDict(from_attributes=True)

class TicketCreate(BaseModel):
     title: str = Field(min_length=3, max_length=200)
     description: str = Field(min_length=5)
     category:str = Field(min_length=2, max_length=50)
     priority: Literal["Low","Medium","High"] = "Medium"
     status: Literal[
          "Open",
          "In Progress",
          "Resolved",
          "Closed"
     ] = "Open"
     requester_id: int = Field(gt=0)

class TicketResponse(BaseModel):
     id: int
     title: str
     description: str
     category: str
     priority: Literal["Low","Medium","High"]
     status: Literal[
          "Open",
          "In Progress",
          "Resolved",
          "Closed"
     ]
     requester_id: int
     created_at: datetime
     updated_at: datetime

     model_config = ConfigDict(from_attributes=True)

class TicketUpdate(BaseModel):
     title: str = Field(min_length=3, max_length=200)
     description: str = Field(min_length=5)
     category:str = Field(min_length=2, max_length=50)
     priority: Literal["Low","Medium","High"] = "Medium"
     status: Literal[
          "Open",
          "In Progress",
         "Resolved",
          "Closed"
     ] = "Open"

class TicketPatch(BaseModel):
     title: str | None = Field (
          default=None,
          min_length=3,
          max_length=200
     )
     description: str | None = Field(
          default=None,
          min_length=5
     )
     category: str | None = Field(
          default=None,
          min_length=2,
          max_length=50
     )
     priority: Literal["Low","Medium","High"] | None = None
     status: Literal[
          "Open",
          "In Progress",
         "Resolved",
          "Closed"
     ] | None = None