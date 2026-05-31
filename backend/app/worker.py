import httpx
from celery import Celery
from datetime import datetime
from app.config import settings
from app.database import SessionLocal
from app.models import City

celery_app = Celery(
    "weather_worker",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND
)

@celery_app.task(name="fetch_weather_data")
def fetch_weather_data(city_id: int):
    # Відкриваємо сесію бази даних вручну, бо ми поза FastAPI
    db = SessionLocal()
    try:
        city = db.query(City).filter(City.id == city_id).first()
        if not city:
            return f"City with id {city_id} not found."

        # Якщо ключа немає, можемо зробити заглушку (для тестування без ключа)
        # Але краще юзати реальний API
        api_key = settings.OPENWEATHER_API_KEY
        if not api_key:
            # Fake data for testing if no API key is provided
            city.temperature = 22.5
            city.humidity = 60
            city.description = "Fake weather (No API key)"
            city.last_updated = datetime.utcnow()
            db.commit()
            return f"Fake weather updated for {city.name} (No API Key)"

        # Реальний запит до OpenWeather
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city.name}&appid={api_key}&units=metric"
        response = httpx.get(url, timeout=10.0)

        if response.status_code == 200:
            data = response.json()
            city.temperature = data["main"]["temp"]
            city.humidity = data["main"]["humidity"]
            city.description = data["weather"][0]["description"]
            city.last_updated = datetime.utcnow()
            db.commit()
            return f"Weather updated successfully for {city.name}"
        else:
            return f"Failed to fetch weather for {city.name}: {response.text}"

    except Exception as e:
        return f"Error updating weather for city {city_id}: {str(e)}"
    finally:
        db.close()

celery_app.conf.broker_connection_retry_on_startup = True