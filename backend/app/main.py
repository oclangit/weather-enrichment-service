from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from app.database import engine, Base, get_db
from app.models import City
from app.schemas import CityCreate, CityResponse
from app.worker import fetch_weather_data

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="Weather Enrichment Service", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/cities", response_model=CityResponse)
def create_city(city_in: CityCreate, db: Session = Depends(get_db)):
    db_city = db.query(City).filter(City.name.ilike(city_in.name)).first()
    if db_city:
        raise HTTPException(status_code=400, detail="City already exists")

    new_city = City(name=city_in.name)
    db.add(new_city)
    db.commit()
    db.refresh(new_city)

    fetch_weather_data.delay(new_city.id)
    return new_city

@app.get("/cities", response_model=List[CityResponse])
def get_cities(db: Session = Depends(get_db)):
    return db.query(City).order_by(City.id.desc()).all()

@app.post("/cities/{city_id}/update")
def update_city_weather(city_id: int, db: Session = Depends(get_db)):
    city = db.query(City).filter(City.id == city_id).first()
    if not city:
        raise HTTPException(status_code=404, detail="City not found")

    fetch_weather_data.delay(city_id)
    return {"message": f"Weather update triggered for {city.name}"}