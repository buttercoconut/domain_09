from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from ..models.models import Permission

router = APIRouter(prefix="/permissions", tags=["permissions"])

_permissions: List[Permission] = []

@router.get("/", response_model=List[Permission])
async def list_permissions():
    return _permissions

@router.post("/", response_model=Permission, status_code=status.HTTP_201_CREATED)
async def create_permission(permission: Permission):
    _permissions.append(permission)
    return permission
