from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from ..models.models import Policy

router = APIRouter(prefix="/policies", tags=["policies"])

_policies: List[Policy] = []

@router.get("/", response_model=List[Policy])
async def list_policies():
    return _policies

@router.post("/", response_model=Policy, status_code=status.HTTP_201_CREATED)
async def create_policy(policy: Policy):
    _policies.append(policy)
    return policy
