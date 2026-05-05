from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from ..models.models import AuditLog

router = APIRouter(prefix="/audit", tags=["audit"])

_audit_logs: List[AuditLog] = []

@router.get("/", response_model=List[AuditLog])
async def list_audit_logs():
    return _audit_logs

@router.post("/", response_model=AuditLog, status_code=status.HTTP_201_CREATED)
async def create_audit_log(log: AuditLog):
    _audit_logs.append(log)
    return log
