from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from ..models.models import Role

router = APIRouter(prefix="/roles", tags=["roles"])

_roles: List[Role] = []

@router.get("/", response_model=List[Role])
async def list_roles():
    return _roles

@router.post("/", response_model=Role, status_code=status.HTTP_201_CREATED)
async def create_role(role: Role):
    _roles.append(role)
    return role
