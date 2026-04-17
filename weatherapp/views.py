from django.shortcuts import render
import urllib.request
import json
import requests

# 🔁 Common function to fetch weather data from OpenWeatherMap API
def get_weather_data(city):
    try:
        api_key = '6d200308a77e59d5a7fee8b61874bb5a'
        url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}'
        source = urllib.request.urlopen(url).read()
        list_of_data = json.loads(source)

        data = {
            "city": city,
            "country_code": str(list_of_data['sys']['country']),
            "coordinate": f"{list_of_data['coord']['lon']}, {list_of_data['coord']['lat']}",
            "temp": f"{list_of_data['main']['temp']}°C",
            "pressure": str(list_of_data['main']['pressure']),
            "humidity": str(list_of_data['main']['humidity']),
            "main": list_of_data['weather'][0]['main'],
            "description": list_of_data['weather'][0]['description'],
            "icon": list_of_data['weather'][0]['icon'],
        }
        return data
    except Exception as city:
        return {"error": f"Could not fetch weather data: {city}"}

# 📍 Function to detect user's city based on IP address
def get_city_from_ip(request):
    try:
        response = requests.get('https://ipapi.co/json/')
        if response.status_code == 200:
            city = response.json().get('city')
            return city
    except Exception as e:
        print(f"IP-based location fetch failed: {e}")
    return None

# 🌐 Main view for weather app
def index(request):
    data = {}

    if request.method == 'POST':
        city = request.POST.get('city')
        if city:
            data = get_weather_data(city)
            data['city'] = city  # Ensure city is available for input and display
    else:
        # Auto-detect city from IP (GET request)
        city = get_city_from_ip(request)
        if city:
            data = get_weather_data(city)
            data['city'] = city

    return render(request, 'main/index.html', data)
