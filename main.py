import requests
from tabulate import tabulate
import os
import sys
import json

 
BASE_URL = 'https://api.weatherapi.com/v1/current.json?key='



def main():
    weather = fetch_weather_data()
    display_weather(weather)

def fetch_weather_data(city):
    # while True:
    #     location  = input("Enter Location:").strip()
    #     if location:
    #         break
    #     else:
    #         print("Locaiton cannot be empty")    
    try:
        with open("api_key.txt") as file:
            api_key = file.read().strip()
        url = BASE_URL + api_key + '&q=' + city
        response = requests.get(url)

    except requests.exceptions.ConnectionError:
        print("Connection error: Check your internet connection or server status")

    except requests.exceptions.Timeout:
        print("Timeout error: Server took too long to respond")

    except requests.exceptions.HTTPError as e:
        status = response.status_code

        if status == 400:
            print("Bad request: Check your input")

        elif status == 401:
            print("Unauthorized: Invalid API key")

        elif status == 403:
            print("Forbidden: Access denied")

        elif status == 404:
            print("Not found: Requested resource does not exist")

        elif status == 429:
            print("Too many requests: API rate limit exceeded")

        elif status >= 500:
            print("Server error: API server is unavailable")

        else:
            print(f"HTTP error: {e}")

    except requests.exceptions.JSONDecodeError:
        print("JSON error: Invalid JSON response received")

    except requests.exceptions.MissingSchema:
        print("Invalid URL format")

    except requests.exceptions.SSLError:
        print("SSL error: Certificate verification failed")

    except requests.exceptions.TooManyRedirects:
        print("Redirect error: Too many redirects")

    except KeyError:
        print("Data error: Missing expected field in response")

    except ValueError:
        print("Value error: Invalid data received")

    except Exception as e:
        print(f"Unexpected error occurred: {e}")
    return response



def display_weather(data):
    try:    
        weather_details = data.json()
        Temperature = weather_details['current']['temp_c']
        Feels_like = weather_details['current']['feelslike_c']
        Humidity = weather_details['current']['humidity']
        wind_speed = weather_details['current']['wind_kph']
        Pressure = weather_details['current']['pressure_mb']
        weather_description = weather_details['current']['condition']['text']
        weather_icon = weather_details['current']['condition']['icon']
        
        return {
            "temperature": Temperature,        
            "feels_like": Feels_like,
            "humidity": Humidity,
            "wind_speed": wind_speed,
            "pressure": Pressure,
            "description": weather_description,
            "icon": weather_icon}
        



    except KeyError as e:
        print(f"Weather data is missing: {e}")

    except ValueError:
        print("Could not decode weather data.")

if __name__ == "__main__":
    main()




#https://api.weatherapi.com/v1/{endpoint}.json?key={API_KEY}&q={LOCATION}