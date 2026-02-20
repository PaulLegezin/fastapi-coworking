from fastapi import FastAPI, Depends, HTTPException, Query, Path
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import and_, select, update, delete
from typing import List, Optional

from database import get_session
from models import DeskType, User, Desk, Booking
from schemas import (
    UserBase, UserResponse, DeskBase,
    DeskResponse, BookingBase, BookingResponse
)

app = FastAPI()

@app.post("/users")
async def create_user(
    user_data: UserBase,
    session: AsyncSession = Depends(get_session)
) -> UserResponse:
    query = await session.execute(select(User).where(User.name == user_data.name))
    if query.scalar_one_or_none():
        raise HTTPException(
            status_code=400,
            detail=f"User with name '{user_data.name}' already exists"
        )
    new_user = User(**user_data.model_dump())
    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)
    return new_user

@app.post("/bookings")
async def create_booking(
    booking_data: BookingBase,
    session: AsyncSession = Depends(get_session)
) -> BookingResponse:
    desk_query = await session.execute(select(Desk).where(Desk.id == booking_data.desk_id))
    desk = desk_query.scalar_one_or_none()

    query = await session.execute(select(Booking).where(and_(
        Booking.desk_id == booking_data.desk_id,
        Booking.start_at < booking_data.end_at,
        Booking.end_at > booking_data.start_at
    )))
    if query.scalar_one_or_none():
        raise HTTPException(
            status_code=400,
            detail=f"Desk is occupated"
        )
    
    total_time = (booking_data.end_at - booking_data.start_at).total_seconds()
    total_time_hours = total_time / 3600
    total_price = int(total_time_hours * desk.price)

    new_booking = Booking(**booking_data.model_dump(), total_cost=total_price)

    session.add(new_booking)
    await session.commit()
    await session.refresh(new_booking)
    return new_booking

