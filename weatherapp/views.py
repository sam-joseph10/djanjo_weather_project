from django.shortcuts import render
from django.contrib import messages
import datetime
import requests

def home(request):
    # Get city from POST request, default to 'hospet'
    city = request.POST.get('city', 'hospet')

    # OpenWeatherMap API
    WEATHER_API_KEY = "3974681e3bc5d93ee8755cd926ff3e2d"
    weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}"
    weather_params = {"units": "metric"}

    # Google Custom Search API
    GOOGLE_API_KEY = "AIzaSyD9cO0jOysdkhHDNAxSRMeDMYBBZ7vx3Fk"
    SEARCH_ENGINE_ID = "c610cbeefc26640e5"
    
    query = city + " 1920x1080"
    page = 1
    start = (page - 1) * 10 + 1
    search_url = f"https://www.googleapis.com/customsearch/v1?key={GOOGLE_API_KEY}&cx={SEARCH_ENGINE_ID}&q={query}&start={start}&searchType=image&imgSize=xlarge"

    try:
        # Fetch weather data
        weather_data = requests.get(weather_url, params=weather_params).json()
        description = weather_data['weather'][0]['description']
        icon = weather_data['weather'][0]['icon']
        temp = weather_data['main']['temp']
        day = datetime.date.today()

        # Fetch city image
        image_url = "https://via.placeholder.com/1920x1080"  # Default fallback image
        search_response = requests.get(search_url).json()

        search_items = search_response.get("items", [])
        if search_items:
            image_url = search_items[0]['link']  # Get first image

        return render(request, 'weatherapp/index.html', { 
            'description': description,
            'icon': icon,
            'temp': temp,
            'city': city,
            'day': day,
            'exception_occurred': False,
            'image_url': image_url
        })

    except Exception as e:
        messages.error(request, 'Entered data is not available to API')
        print(f"Error: {e}")  # Log error for debugging

        day = datetime.date.today()
        return render(request, 'weatherapp/index.html', { 
            'description': 'clear sky',
            'icon': '01d',
            'temp': '25',
            'city': 'hospet',
            'day': day,
            'exception_occurred': True,
            'image_url': "https://via.placeholder.com/1920x1080"  # Default fallback image
        })
