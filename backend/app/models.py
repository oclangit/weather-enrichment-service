from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.database import Base


class City(Base):
    __tablename__ = "cities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)

    temperature = Column(Float, nullable=True)
    humidity = Column(Integer, nullable=True)
    description = Column(String, nullable=True)

    last_updated = Column(DateTime, default=datetime.utcnow, nullable=True)