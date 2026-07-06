"""
============================================================
                    WEATHER DISPLAY MODULE
============================================================

Description:
Processes and displays weather information.

Developer : Harsh Bhanarkar
Internship: Synent Technologies

============================================================
"""

from datetime import datetime


def display_weather(weather_data):
    """
    Display weather information in a formatted way.
    """

    if weather_data is None:
        return

    city = weather_data["name"]
    country = weather_data["sys"]["country"]

    temperature = weather_data["main"]["temp"]
    feels_like = weather_data["main"]["feels_like"]
    humidity = weather_data["main"]["humidity"]
    pressure = weather_data["main"]["pressure"]

    condition = weather_data["weather"][0]["main"]

    wind_speed = weather_data["wind"]["speed"]

    visibility = weather_data.get("visibility", 0) / 1000

    sunrise = datetime.fromtimestamp(
        weather_data["sys"]["sunrise"]
    ).strftime("%I:%M %p")

    sunset = datetime.fromtimestamp(
        weather_data["sys"]["sunset"]
    ).strftime("%I:%M %p")

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

    print("\n" + "=" * 60)
    print("               WEATHER INFORMATION")
    print("=" * 60)

    print(f"Date & Time : {current_time}")
    print(f"City        : {city}")
    print(f"Country     : {country}")

    print("-" * 60)

    print(f"Temperature : {temperature} °C")
    print(f"Feels Like  : {feels_like} °C")
    print(f"Humidity    : {humidity}%")
    print(f"Pressure    : {pressure} hPa")

    print("-" * 60)

    print(f"Condition   : {condition}")
    print(f"Wind Speed  : {wind_speed} m/s")
    print(f"Visibility  : {visibility} km")

    print("-" * 60)

    print(f"Sunrise     : {sunrise}")
    print(f"Sunset      : {sunset}")

    print("=" * 60)