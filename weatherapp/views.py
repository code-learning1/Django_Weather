# weatherapp/views.py

import requests
from django.shortcuts import render

def index(request):
    API_KEY = '9935c002f4e9daa1076fc04247a7b44a'
    city = request.GET.get('city', 'London')  # Default to London if no city is provided
    url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        weather_data = {
            'city': data['name'],
            'temperature': data['main']['temp'],
            'description': data['weather'][0]['description'],
            'icon': data['weather'][0]['icon'],
        }
    except Exception as e:
        weather_data = {'error': str(e)}

    return render(request, 'index.html', {'weather': weather_data})