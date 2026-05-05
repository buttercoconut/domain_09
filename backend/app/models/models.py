from pydantic import BaseModel
from typing import List, Optional

class User(BaseModel):
    id: int
    username: str
    email: str
    roles: List[str] = []

class Role(BaseModel):
    id: int
    name: str
    permissions: List[str] = []

class Permission(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

class Policy(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    rules: List[dict] = []

class AuditLog(BaseModel):
    id: int
    user_id: int
    action: str
    timestamp: str
    details: Optional[str] = None
