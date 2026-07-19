import requests
from tabulate import tabulate
import os
import sys
import json

api_key = open("api_key.txt", 'r').read() # paste your api key inside the api_key.txt file
base_url = 'https://api.weatherapi.com/v1/current.json?key='
location  = input("Enter Location:") 
url = base_url + api_key + '&q=' + location

try:
    data = requests.get(url).json()
    Temperature = data['current']['temp_c']
    Feels_like = data['current']['feelslike_c']
    Humidity = data['current']['humidity']
    wind_speed = data['current']['wind_kph']
    Pressure = data['current']['pressure_mb']
    weather_description = ''
    weather_icon = data['current']['condition']['icon']
    print(Temperature, Feels_like, Humidity, wind_speed, Pressure, weather_icon)

except Exception as e:
    print("something went wrong", repr(e))





#https://api.weatherapi.com/v1/{endpoint}.json?key={API_KEY}&q={LOCATION}