from datetime import datetime
from unittest.mock import patch, MagicMock
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.worker import fetch_weather_data
from app.models import City, Base

# Створюємо окрему тестову базу SQLite для воркера
engine = create_engine("sqlite:///./test_worker.db", connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def test_fetch_weather_data_updates_city():
    # 1. Підготовка бази
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()

    city = City(name="Kyiv")
    db.add(city)
    db.commit()
    city_id = city.id  # Зберігаємо ID, щоб потім дістати з бази
    db.close()  # Закриваємо сесію тесту

    # 2. Мокаємо API OpenWeather
    fake_response = MagicMock()
    fake_response.status_code = 200
    fake_response.json.return_value = {
        "main": {"temp": 18.5, "humidity": 70},
        "weather": [{"description": "clear sky"}]
    }

    # 3. Виконуємо функцію з моками
    # Мокаємо SessionLocal, але ТЕПЕР ПОВЕРТАЄМО ФАБРИКУ сесій,
    # щоб воркер міг сам відкрити і закрити сесію, як він і робить у реальності!
    with patch("app.worker.SessionLocal", TestingSessionLocal):
        with patch("app.worker.settings.OPENWEATHER_API_KEY", "test-key"):
            with patch("app.worker.httpx.get", return_value=fake_response):
                result = fetch_weather_data(city_id)

    # 4. Перевіряємо результат
    # Відкриваємо нову сесію, щоб перевірити, чи воркер зберіг дані
    db_verify = TestingSessionLocal()
    updated_city = db_verify.query(City).filter(City.id == city_id).first()

    assert updated_city.temperature == 18.5
    assert updated_city.humidity == 70
    assert updated_city.description == "clear sky"
    assert updated_city.last_updated is not None
    assert "updated successfully" in result
    db_verify.close()