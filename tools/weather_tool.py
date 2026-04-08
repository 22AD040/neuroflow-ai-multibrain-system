import requests
import os
import re

def extract_city(query):
    query = query.lower()

   
    query = re.sub(r"weather in", "", query)

    return query.strip()

def get_weather(query):
    city = extract_city(query)

    key = os.getenv("WEATHER_API_KEY")

    if not key:
        return "❌ WEATHER_API_KEY missing"

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={key}&units=metric"

    try:
        res = requests.get(url).json()

        if res.get("cod") != 200:
            return f"❌ City not found: {city}"

        return f"""
🌤 Weather Report

📍 City: {city.title()}
🌡 Temp: {res['main']['temp']}°C
💧 Humidity: {res['main']['humidity']}%
☁ Condition: {res['weather'][0]['description']}
"""

    except:
        return "❌ API Error"