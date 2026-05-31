from unittest.mock import patch

@patch("app.main.fetch_weather_data.delay")
def test_create_city(mock_delay, client):
    response = client.post("/cities", json={"name": "Kyiv"})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Kyiv"
    assert "id" in data
    # Перевіряємо, що Celery-таска була викликана
    mock_delay.assert_called_once_with(data["id"])

@patch("app.main.fetch_weather_data.delay")
def test_get_cities(mock_delay, client):
    client.post("/cities", json={"name": "Kyiv"})
    response = client.get("/cities")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "Kyiv"

@patch("app.main.fetch_weather_data.delay")
def test_update_city_weather(mock_delay, client):
    created = client.post("/cities", json={"name": "Kyiv"}).json()
    response = client.post(f'/cities/{created["id"]}/update')
    assert response.status_code == 200
    assert "Weather update triggered" in response.json()["message"]