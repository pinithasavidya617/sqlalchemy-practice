# ------------------------------------------------------------
# database.py
# Handles the async database connection setup.
# ------------------------------------------------------------

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = "mysql+aiomysql://user:password@localhost/petcare_db"

# Create an async database engine
engine = create_async_engine(DATABASE_URL, echo=True)  # echo=True prints SQL logs

# Create an async session factory
AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,          # use AsyncSession class
    expire_on_commit=False
)

# Base class for all our SQLAlchemy models
Base = declarative_base()

# Dependency for FastAPI routes — gives a DB session and closes it after use
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
