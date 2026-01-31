# ------------------------------------------------------------
# models.py
# Defines our database tables using SQLAlchemy models.
# ------------------------------------------------------------

from sqlalchemy import Column, Integer, String
from .database import Base

# Example table: Owner
class Owner(Base):
    __tablename__ = "owners"       # Table name in the DB

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    email = Column(String(100), unique=True, index=True)
