import requests
from tabulate import tabulate
import os
import sys
import json

api_key = open("api_key.txt", 'r').read() # paste your api key inside the api_key.txt file
base_url = 'https://api.weatherapi.com/v1/current.json?key='
location  = '&q=Kolkata' # modify lccation according to your need
url = base_url + api_key + location
try:
    data = requests.get(url).json()
    with open("data.json", mode="w", encoding="utf-8") as write_file:
        json.dump(data, write_file, indent=2)
    #print(json.dumps(data, indent=2))
except Exception as e:
    print("something went wrong", repr(e))




#https://api.weatherapi.com/v1/{endpoint}.json?key={API_KEY}&q={LOCATION}