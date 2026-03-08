import requests
from config import API_KEY


def get_weather_alerts(lat, lon):

    url = "https://api.openweathermap.org/data/2.5/onecall"

    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:

        data = response.json()

        alerts = []

        if "alerts" in data:
            for alert in data["alerts"]:
                alerts.append({
                    "event": alert["event"],
                    "description": alert["description"]
                })

        return alerts

    return []