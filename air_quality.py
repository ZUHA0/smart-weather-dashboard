import requests


def get_air_quality(latitude, longitude):

    url = "https://air-quality-api.open-meteo.com/v1/air-quality"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "pm10,pm2_5,carbon_monoxide,ozone"
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:

        data = response.json()

        air_data = {
            "pm10": data["current"]["pm10"],
            "pm2_5": data["current"]["pm2_5"],
            "ozone": data["current"]["ozone"]
        }

        return air_data

    return None