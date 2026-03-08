import requests
from config import API_KEY


def get_historical_weather(lat, lon):

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:

        data = response.json()

        history = {
            "temp": data["main"]["temp"],
            "humidity": data["main"]["humidity"]
        }

        return history

    return None