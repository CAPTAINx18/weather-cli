import requests

API_KEY = "your_api_key_here"

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

# print(data)
if data['cod'] == 200:
    print(f"\nCity: {data['name']}, {data['sys']['country']}")
    print(f"Temperature: {data['main']['temp']}°C")
    print(f"Feels like: {data['main']['feels_like']}°C")
    print(f"Humidity: {data['main']['humidity']}%")
    print(f"Pressure: {data['main']['pressure']} hPa")
    print(f"Weather: {data['weather'][0]['description']}")
    print(f"Wind Speed: {data['wind']['speed']} m/s")
else:
    print(f"Error: {data['message']}")