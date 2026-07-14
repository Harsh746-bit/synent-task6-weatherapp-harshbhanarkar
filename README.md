#  Weather App (CLI)

A Python Command-Line Interface (CLI) application that fetches and displays real-time weather information using the OpenWeatherMap API. The application provides accurate weather details for any valid city and handles invalid inputs and network errors gracefully.

---
## 🎥 Demo Video

[![Watch the Demo]([)](https://www.youtube.com/watch?v=dQw4w9WgXcQ)](https://youtu.be/CdH2m7UIO28
task 6)
##  Features

- Search weather by city name
-  Current Temperature
-  Feels Like Temperature
-  Humidity
-  Weather Condition
-  Wind Speed
- Atmospheric Pressure
-  Visibility
-  Sunrise Time
-  Sunset Time
-  Country Information
-  Current Date & Time
-  Handles invalid city names
-  Handles internet/API connection errors
-  Interactive CLI Menu

---

##  Technologies Used

- Python 3
- OpenWeatherMap API
- requests
- python-dotenv

---

##  Project Structure

```
synent-task6-weatherapp/
│
├── assets/
├── docs/
├── modules/
│   ├── __init__.py
│   ├── api.py
│   ├── menu.py
│   ├── weather.py
│   └── utils.py
│
├── .gitignore
├── .env (Not uploaded to GitHub)
├── main.py
├── requirements.txt
└── README.md
```

---

##  Installation

### Clone the repository

```bash
git clone https://github.com/Harsh746-bit/synent-task6-weatherapp-harshbhanarkar.git
```

### Navigate to the project

```bash
cd synent-task6-weatherapp-harshbhanarkar
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

##  API Configuration

Create a `.env` file in the project root and add your OpenWeatherMap API key.

```env
API_KEY=YOUR_OPENWEATHERMAP_API_KEY
```

You can get a free API key from:

https://openweathermap.org/api

---

##  Run the Application

```bash
python main.py
```

---

##  Sample Output

```
============================================================
               WEATHER INFORMATION
============================================================

Date & Time : 06-07-2026 11:45 AM

City        : Pune
Country     : IN

------------------------------------------------------------

Temperature : 29 °C
Feels Like  : 31 °C
Humidity    : 72%
Pressure    : 1008 hPa

------------------------------------------------------------

Condition   : Clouds
Wind Speed  : 2.6 m/s
Visibility  : 10 km

------------------------------------------------------------

Sunrise     : 06:04 AM
Sunset      : 07:17 PM

============================================================
```

---

##  Screenshots

### Home Screen

> Add screenshot in:

```
assets/home.png
```

### Weather Output

> Add screenshot in:

```
assets/output.png
```

---

##  Future Enhancements

- 5-Day Weather Forecast
- Search History
- Weather Icons
- Unit Conversion (°C / °F)
- Multiple Language Support

---

##  Internship

Developed as part of the **Synent Technologies Python Development Internship Program**.

---

##  Developer

**Harsh Bhanarkar**

GitHub: https://github.com/Harsh746-bit
