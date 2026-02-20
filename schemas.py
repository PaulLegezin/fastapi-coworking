from pydantic import BaseModel, Field, EmailStr
from datetime import date, datetime
from typing import Optional, List
from enum import Enum
from models import DeskType


class UserBase(BaseModel):
    name: str = Field(min_length=2, max_length=35)
    email: EmailStr

class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True


class DeskBase(BaseModel):
    number: int = Field(ge=1, le=20)
    type: DeskType
    price: int = Field(ge=1)

    bookings: list["BookingResponse"]

class DeskResponse(DeskBase):
    id: int

    class Config:
        from_attributes = True


class BookingBase(BaseModel):
    user_id: int
    desk_id: int
    start_at: datetime
    end_at: datetime

class BookingResponse(BookingBase):
    id: int
    user: UserResponse
    desk: DeskResponse
    total_cost: int

    class Config:
        from_attributes = True

