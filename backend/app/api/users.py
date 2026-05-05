from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from ..models.models import User

router = APIRouter(prefix="/users", tags=["users"])

_users: List[User] = []

@router.get("/", response_model=List[User])
async def list_users():
    return _users

@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user: User):
    _users.append(user)
    return user
