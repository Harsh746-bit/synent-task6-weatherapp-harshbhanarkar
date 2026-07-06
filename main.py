"""
============================================================
                    WEATHER APP (CLI)
============================================================

Developer : Harsh Bhanarkar
Internship: Synent Technologies

Description:
A command-line weather application that fetches
real-time weather information using OpenWeatherMap API.

============================================================
"""

from modules.menu import (
    display_header,
    display_main_menu,
    display_about,
    display_exit,
)

from modules.utils import (
    get_city_name,
    continue_program,
)

from modules.api import fetch_weather
from modules.weather import display_weather


def check_weather():
    """
    Handle weather checking process.
    """

    while True:

        city = get_city_name()

        weather_data = fetch_weather(city)

        if weather_data:
            display_weather(weather_data)

        if not continue_program():
            break


def main():
    """
    Main application loop.
    """

    while True:

        display_header()
        display_main_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            check_weather()

        elif choice == "2":
            display_about()
            input("\nPress Enter to continue...")

        elif choice == "3":
            display_exit()
            break

        else:
            print("\nInvalid choice!")
            input("Press Enter to continue...")


if __name__ == "__main__":
    main()