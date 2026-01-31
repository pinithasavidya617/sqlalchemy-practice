# ------------------------------------------------------------
# main.py
# The main FastAPI app — defines routes that call database functions.
# ------------------------------------------------------------

from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from .database import get_db, engine, Base
from . import crud, models

app = FastAPI(title="PetCare API (Async Example)")

# Create tables when the app starts (for demo/testing)
@app.on_event("startup")
async def startup_event():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Route to create a new owner
@app.post("/owners/")
async def create_owner(name: str, email: str, db: AsyncSession = Depends(get_db)):
    return await crud.create_owner(db, name, email)

# Route to get all owners
@app.get("/owners/")
async def list_owners(db: AsyncSession = Depends(get_db)):
    return await crud.get_owners(db)
