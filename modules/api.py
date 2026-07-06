"""
============================================================
                    WEATHER API MODULE
============================================================

Description:
Handles communication with the OpenWeatherMap API.

Developer : Harsh Bhanarkar
Internship: Synent Technologies

============================================================
"""

import requests
import os

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def fetch_weather(city_name):
    """
    Fetch weather information for the given city.
    """

    parameters = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric"
    }

    try:

        response = requests.get(
            BASE_URL,
            params=parameters,
            timeout=10
        )

        if response.status_code == 200:
            return response.json()

        elif response.status_code == 404:
            print("\nCity not found.")
            return None

        else:
            print("\nUnable to fetch weather information.")
            return None

    except requests.exceptions.ConnectionError:
        print("\nNo internet connection.")

    except requests.exceptions.Timeout:
        print("\nRequest timed out.")

    except requests.exceptions.RequestException:
        print("\nSomething went wrong while connecting to the API.")

    return None