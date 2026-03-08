import requests
from config import API_KEY


def get_forecast(lat, lon):

    url = "https://api.openweathermap.org/data/2.5/forecast"

    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:

        data = response.json()

        forecast_data = []

        for item in data["list"][:7]:

            day = {
                "temp": item["main"]["temp"],
                "weather": item["weather"][0]["description"],
                "time": item["dt_txt"]
            }

            forecast_data.append(day)

        return forecast_data

    return None