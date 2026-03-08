from forecast_api import get_forecast
from air_quality import get_air_quality
from flask import Flask, render_template, request
from weather_api import get_weather

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():

    weather = None
    air_quality = None
    forecast = None

    if request.method == "POST":
        city = request.form.get("city")

        weather = get_weather(city)

        if weather:
            air_quality = get_air_quality(weather["lat"], weather["lon"])
            forecast = get_forecast(weather["lat"], weather["lon"])

    return render_template(
        "index.html",
        weather=weather,
        air_quality=air_quality,
        forecast=forecast
    )


if __name__ == "__main__":
    app.run(debug=True)