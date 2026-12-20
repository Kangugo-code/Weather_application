Python Weather Application

A desktop weather application developed using Python and PyQt5, integrated with the OpenWeather API to retrieve and display current weather information based on a user's selected city.

Features
- Search for weather information using city names.
- Display current temperature and weather conditions.
- Display humidity, wind speed and atmospheric pressure.
- Switch between Celsius and Fahrenheit.
- Handle invalid city names, API errors and network failures.
- User-friendly graphical interface.

Technologies Used
- Python
- PyQt5
- Requests
- OpenWeather API

Installation and Setup

1. Clone or download this repository.
2. Install the required dependencies:

   `pip install -r requirements.txt`

3. Create an account at [OpenWeather](https://openweathermap.org/) and obtain your own API key.
4. Configure your API key as an environment variable on Windows:

   `setx OPENWEATHER_API_KEY "YOUR_API_KEY"`

5. Restart your terminal or development environment.
6. Run the application:

   `python weather.py`

*Replace `weather.py` with your actual Python filename if different.*

API Key Security
The application uses an environment variable to protect API credentials. No personal API key is included in the repository. Each user must obtain and configure their own API key.

Skills Demonstrated
Python programming, GUI development, API integration, HTTP requests, JSON data processing, exception handling and application development.

Project Purpose
Developed as a personal project to strengthen practical Python programming skills and demonstrate the development of a real-world desktop application.
