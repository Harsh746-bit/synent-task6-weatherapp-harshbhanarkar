"""
============================================================
                    MENU MODULE
============================================================

Description:
Contains functions to display the application menu.

Developer : Harsh Bhanarkar
Internship: Synent Technologies

============================================================
"""


def display_header():
    """Display application header."""

    print("\n" + "=" * 60)
    print("               WEATHER APP (CLI)")
    print("=" * 60)
    print("     Real-Time Weather Information")
    print("=" * 60)


def display_main_menu():
    """Display the main menu."""

    print("\nMain Menu")
    print("-" * 25)
    print("1. Check Weather")
    print("2. About")
    print("3. Exit")


def display_about():
    """Display project information."""

    print("\nProject Information")
    print("-" * 25)
    print("Project    : Weather App (CLI)")
    print("Developer  : Harsh Bhanarkar")
    print("Internship : Synent Technologies")
    print("Language   : Python")
    print("Version    : 1.0")


def display_exit():
    """Display exit message."""

    print("\nThank you for using Weather App.")
    print("Goodbye!")