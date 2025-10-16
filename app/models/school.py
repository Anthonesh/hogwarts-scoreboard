from sqlalchemy import Column, Integer, String
from app.core.database import Base

class School(Base):
    __tablename__ = "schools"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    points = Column(Integer, default=0, nullable=False)