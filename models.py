import enum
from datetime import date, datetime
from sqlalchemy import ForeignKey, Computed, func
from database import Base
from sqlalchemy.orm import relationship, Mapped, mapped_column

class DeskType(enum.Enum):
    window = "у окна"
    monitor = "с монитором"

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(unique=True)
    email: Mapped[str] = mapped_column(unique=True)

class Desk(Base):
    __tablename__ = "desks"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    number: Mapped[int] 
    type: Mapped[DeskType]
    price: Mapped[int] 

    bookings: Mapped[list["Booking"]] = relationship(back_populates="desk")

class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    desk_id: Mapped[int]= mapped_column(ForeignKey("desks.id"))
    start_at: Mapped[datetime]
    end_at: Mapped[datetime]
    total_cost: Mapped[int] = mapped_column(Computed("desks.price" * ("bookings.end_at" - "bookings.start_at")))

    user: Mapped["User"] = relationship()
    desk: Mapped[Desk] = relationship(back_populates="bookings")
