from fastapi import FastAPI, Depends, HTTPException, Query, Path
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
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
    new_user = User(**user_data.model_dump())
    session.add(new_user)
    session.refrash