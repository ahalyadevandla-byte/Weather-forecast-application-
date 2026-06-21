import requests

# Enter your OpenWeather API key
API_KEY = "your_api_key_here"

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    print("\n🌤️ Weather Forecast")
    print("-------------------")
    print("City:", city)
    print("Temperature:", temperature, "°C")
    print("Weather:", weather)
    print("Humidity:", humidity, "%")
    print("Wind Speed:", wind_speed, "m/s")

else:
    print("City not found or API error")
