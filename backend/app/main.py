from fastapi import FastAPI
from .api import users, roles, permissions, policies, audit

app = FastAPI(title="Access Control API")

app.include_router(users.router)
app.include_router(roles.router)
app.include_router(permissions.router)
app.include_router(policies.router)
app.include_router(audit.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the Access Control API"}
