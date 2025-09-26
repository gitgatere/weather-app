import requests

API_KEY = "d7c2f13b9d79cebb94d2d02876e33e4a"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if response.status_code == 200:
        city_name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]

        print(f"\n📍 Weather in {city_name}, {country}")
        print(f"🌡️ Temperature: {temp}°C")
        print(f"☁️ Condition: {description.capitalize()}")
        print(f"💧 Humidity: {humidity}%")
        print(f"💨 Wind speed: {wind} m/s\n")

    else:
        print("❌ Error:", data.get("message", "Unable to fetch weather"))

while True:
    city = input("Enter a city (or type 'exit' to quit): ").strip()
    if city.lower() == "exit":
        print("Goodbye! 👋")
        break
    get_weather(city)
