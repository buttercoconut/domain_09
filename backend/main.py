from fastapi import FastAPI
from app.api import auth, users, policies

app = FastAPI(title="Access Control System API", version="1.0.0")

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(policies.router, prefix="/policies", tags=["policies"])

@app.get("/", tags=["health"])
async def read_root():
    return {"message": "Access Control System API is running."}

# If running directly
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
