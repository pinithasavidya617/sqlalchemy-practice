# ------------------------------------------------------------
# crud.py
# Contains reusable database functions (CRUD = Create, Read, Update, Delete)
# ------------------------------------------------------------

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from . import models

# CREATE owner
async def create_owner(db: AsyncSession, name: str, email: str):
    new_owner = models.Owner(name=name, email=email)
    db.add(new_owner)
    await db.commit()        # commit changes
    await db.refresh(new_owner)  # refresh to get updated fields (like ID)
    return new_owner

# READ all owners
async def get_owners(db: AsyncSession):
    result = await db.execute(select(models.Owner))
    return result.scalars().all()  # returns list of Owner objects
