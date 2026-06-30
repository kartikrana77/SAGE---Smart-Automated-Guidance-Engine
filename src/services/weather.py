import requests
from config import Config

class WeatherService:

    @staticmethod
    def get_weather(city):

        url =(
             "https://api.openweathermap.org/data/2.5/weather"
             f"?q={city}"
            f"&appid={Config.OPENWEATHER_API_KEY}"
            "&units=metric"
        )
        response = requests.get(url)

        if response.status_code != 200:
            return "I couldn't find that location."

        data = response.json()

        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        hum = data['main']['humidity']

        return f"It is {temp:.0f} degrees Celsius with {desc} and  humidity is {hum} in {city}."