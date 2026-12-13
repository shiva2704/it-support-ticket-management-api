from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
     DateTime,
     ForeignKey,
     String,
     Text,
     func
)

from sqlalchemy.orm import (
     Mapped,
     mapped_column,
     relationship
)

from app.database import Base

class User(Base):

     __tablename__="users"

     id: Mapped[int] = mapped_column(
          primary_key=True,
          index=True
     )

     name: Mapped[str] = mapped_column(
          String(100),
          nullable=False
     )

     email: Mapped[str] = mapped_column(
          String(255),
          unique=True,
          index=True,
          nullable=False
     )

     department: Mapped[str] = mapped_column(
          String(100),
          nullable=False
     )

     created_at: Mapped[datetime] = mapped_column(
          DateTime,
          server_default=func.now(),
          nullable=False
     )

     tickets: Mapped[list["Ticket"]] = relationship(
          back_populates="requester"
     )

class Ticket(Base):

     __tablename__ = "tickets"

     id: Mapped[int] = mapped_column(
          primary_key=True,
          index=True
     )

     title: Mapped[str] = mapped_column(
          String(100),
          nullable=False
     )

     description: Mapped[str] = mapped_column(
          Text,
          nullable=False
     )

     category: Mapped[str] = mapped_column(
          String(50),
          nullable=False
     )

     priority: Mapped[str] = mapped_column(
          String(20),
          default="Medium",
          nullable=False
     )

     status: Mapped[str] = mapped_column(
          String(20),
          default="Open",
          nullable=False
     )

     requester_id: Mapped[int] = mapped_column(
          ForeignKey("users.id", ondelete="RESTRICT"),
          nullable=False,
          index=True
     )

     created_at: Mapped[datetime] = mapped_column(
          DateTime,
          server_default=func.now(),
          nullable=False
     )

     updated_at: Mapped[datetime] = mapped_column(
          DateTime,
          server_default=func.now(),
          onupdate=func.now(),
          nullable=False
     )

     requester: Mapped[User] = relationship(
          back_populates="tickets"
     )