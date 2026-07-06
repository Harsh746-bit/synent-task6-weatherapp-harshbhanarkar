"""
============================================================
                    UTILITY MODULE
============================================================

Description:
Contains helper functions for user input validation.

Developer : Harsh Bhanarkar
Internship: Synent Technologies

============================================================
"""


def get_city_name():
    """
    Ask the user to enter a city name.
    """

    while True:

        city = input("\nEnter City Name: ").strip()

        if city:
            return city

        print("City name cannot be empty. Please try again.")


def continue_program():
    """
    Ask the user if they want to continue.
    """

    while True:

        choice = input("\nCheck another city? (Y/N): ").strip().lower()

        if choice in ("y", "yes"):
            return True

        if choice in ("n", "no"):
            return False

        print("Invalid input! Please enter Y or N.")