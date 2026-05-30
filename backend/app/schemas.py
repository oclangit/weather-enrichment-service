from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CityCreate(BaseModel):
    name: str

class CityResponse(BaseModel):
    id: int
    name: str
    temperature: Optional[float] = None
    humidity: Optional[int] = None
    description: Optional[str] = None
    last_updated: Optional[datetime] = None

    class Config:
        from_attributes = True