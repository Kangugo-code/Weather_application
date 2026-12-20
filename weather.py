
import sys
import requests

from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QGridLayout, QComboBox
)

from PyQt5.QtCore import Qt


class WeatherApp(QWidget):

    def __init__(self):
        super().__init__()

        # ==========================================
        # Creating the main widgets.o
        # ==========================================

        self.city_label = QLabel("Enter city name:")
        self.city_input = QLineEdit()
        self.get_weather_button = QPushButton("Get Weather")

        self.temperature_label = QLabel()
        self.emoji_label = QLabel()
        self.description_label = QLabel()

        # ==========================================
        # nFEATURE 1: Humidity display
        # nFEATURE 2: Wind speed display
        # nFEATURE 3: Atmospheric pressure display
        # ==========================================

        self.humidity_label = QLabel("Humidity: --")
        self.wind_label = QLabel("Wind Speed: --")
        self.pressure_label = QLabel("Pressure: --")

        # ==========================================
        # nFEATURE 4: Temperature unit selection
        # ==========================================

        self.unit_combo = QComboBox()

        self.unit_combo.addItem("Celsius (°C)", "metric")
        self.unit_combo.addItem("Fahrenheit (°F)", "imperial")

        # Initialize the interface
        self.initUI()

    def initUI(self):

        # ==========================================
        # Window initialization.o
        # ==========================================

        self.setWindowTitle("Weather App")
        self.setGeometry(500, 200, 650, 750)
        self.setMinimumSize(450, 600)

        # ==========================================
        # Improved GUI layout.n
        # ==========================================

        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(25, 25, 25, 25)

        # Application heading
        heading = QLabel("WEATHER APPLICATION")
        heading.setObjectName("heading")
        heading.setAlignment(Qt.AlignCenter)

        # city label and input.o
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.city_input.setPlaceholderText("Enter a city e.g. Nairobi")

        # Arrange city input and button horizontally
        input_layout = QHBoxLayout()

        input_layout.addWidget(self.city_input)
        input_layout.addWidget(self.get_weather_button)

        # Temperature unit selection
        unit_label = QLabel("Temperature Unit:")
        unit_label.setAlignment(Qt.AlignCenter)

        self.unit_combo.setMinimumHeight(40)

        # Original weather display
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        # ==========================================
        # Arrange additional weather information.n
        # ==========================================

        weather_grid = QGridLayout()
        weather_grid.setSpacing(15)

        self.humidity_label.setAlignment(Qt.AlignCenter)
        self.wind_label.setAlignment(Qt.AlignCenter)
        self.pressure_label.setAlignment(Qt.AlignCenter)

        weather_grid.addWidget(self.humidity_label, 0, 0)
        weather_grid.addWidget(self.wind_label, 0, 1)
        weather_grid.addWidget(self.pressure_label, 1, 0, 1, 2)

        # Add widgets to the main layout
        main_layout.addWidget(heading)
        main_layout.addWidget(self.city_label)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(unit_label)
        main_layout.addWidget(self.unit_combo)
        main_layout.addWidget(self.temperature_label)
        main_layout.addWidget(self.emoji_label)
        main_layout.addWidget(self.description_label)
        main_layout.addLayout(weather_grid)

        self.setLayout(main_layout)

        # ==========================================
        # Improved GUI styling.n
        # ==========================================

        self.setStyleSheet("""
            QWidget {
                background-color: #172B4D;
                color: white;
                font-family: Arial;
            }

            QLabel#heading {
                font-size: 28px;
                font-weight: bold;
                color: #64D8CB;
                padding: 15px;
            }

            QLabel {
                font-size: 18px;
            }

            QLineEdit {
                background-color: white;
                color: #172B4D;
                font-size: 18px;
                padding: 12px;
                border-radius: 8px;
            }

            QPushButton {
                background-color: #00A8A8;
                color: white;
                font-size: 16px;
                font-weight: bold;
                padding: 12px;
                border-radius: 8px;
            }

            QPushButton:hover {
                background-color: #007F86;
            }

            QComboBox {
                background-color: white;
                color: #172B4D;
                font-size: 17px;
                padding: 8px;
                border-radius: 8px;
            }

            QLabel#temperature_label {
                font-size: 65px;
                font-weight: bold;
                color: #FFD166;
            }

            QLabel#emoji_label {
                font-size: 85px;
                font-family: "Segoe UI Emoji";
            }

            QLabel#description_label {
                font-size: 25px;
                font-style: italic;
                color: #64D8CB;
            }

            QLabel#humidity_label,
            QLabel#wind_label,
            QLabel#pressure_label {
                background-color: #25466F;
                font-size: 17px;
                padding: 15px;
                border-radius: 10px;
            }
        """)

        # Assign object names for styling
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.humidity_label.setObjectName("humidity_label")
        self.wind_label.setObjectName("wind_label")
        self.pressure_label.setObjectName("pressure_label")

        # ORIGINAL CODE: Connect button to weather function
        self.get_weather_button.clicked.connect(self.get_weather)

    # ==========================================
    # IMPROVED ERROR HANDLING.o
    # ==========================================

    def get_weather(self):

        api_key = ""

        city = self.city_input.text().strip()

        # NEW: Check for empty city input
        if not city:
            self.display_error("Please enter a city name")
            return

        url = "https://api.openweathermap.org/data/2.5/weather"

        try:

            response = requests.get(
                url,
                params={
                    "q": city,
                    "appid": api_key,
                    "units": self.unit_combo.currentData()
                },
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            self.display_weather(data)

        # Improved HTTP error handling.n
        except requests.exceptions.HTTPError:

            if response.status_code == 400:
                message = "Bad request:\nCheck your city name"

            elif response.status_code == 401:
                message = "Unauthorized:\nCheck your API key"

            elif response.status_code == 403:
                message = "Forbidden:\nAccess denied"

            elif response.status_code == 404:
                message = "City not found:\nCheck your spelling"

            elif response.status_code == 429:
                message = "Too many requests:\nTry again later"

            elif response.status_code >= 500:
                message = "Weather server error:\nTry again later"

            else:
                message = f"HTTP error: {response.status_code}"

            self.display_error(message)

        # Handle internet connection problems.n
        except requests.exceptions.ConnectionError:

            self.display_error(
                "Connection error:\nCheck your internet connection"
            )

        # Handle timeout errors.n
        except requests.exceptions.Timeout:

            self.display_error(
                "Timeout error:\nThe request took too long"
            )

        # Handle invalid JSON responses.n
        except requests.exceptions.JSONDecodeError:

            self.display_error(
                "Invalid response:\nCould not read weather data"
            )

        # Handle other request errors.n
        except requests.exceptions.RequestException as req_error:

            self.display_error(
                f"Request error:\n{req_error}"
            )

        # Handle unexpected response data.n
        except (KeyError, IndexError, TypeError, ValueError):

            self.display_error(
                "Invalid weather data received"
            )

    # ==========================================
    # Display error messages.o
    # I Clear all weather information
    # ==========================================

    def display_error(self, message):

        self.temperature_label.setText(message)
        self.temperature_label.setStyleSheet(
            "font-size: 22px; color: #FF7777;"
        )

        self.emoji_label.clear()
        self.description_label.clear()

        self.humidity_label.setText("Humidity: --")
        self.wind_label.setText("Wind Speed: --")
        self.pressure_label.setText("Pressure: --")

    # ==========================================
    # WEATHER INFORMATIONon
    # ==========================================

    def display_weather(self, data):

        # Get temperature
        temperature = data["main"]["temp"]

        # Get selected temperature unit
        unit = self.unit_combo.currentData()

        if unit == "metric":
            temperature_symbol = "°C"
            wind_unit = "m/s"

        else:
            temperature_symbol = "°F"
            wind_unit = "mph"

        # Get weather ID and description.o
        weather_id = data["weather"][0]["id"]

        weather_description = data["weather"][0]["description"]

        # Display temperature.o
        self.temperature_label.setStyleSheet(
            "font-size: 65px; color: #FFD166;"
        )

        self.temperature_label.setText(
            f"{temperature:.1f}{temperature_symbol}"
        )

        # Display weather emoji.o
        self.emoji_label.setText(
            self.get_weather_emoji(weather_id)
        )

        # Display description.o
        self.description_label.setText(
            weather_description.capitalize()
        )

        # ==========================================
        # NfDisplay humidity
        # ==========================================

        humidity = data["main"]["humidity"]

        self.humidity_label.setText(
            f"Humidity\n{humidity}%"
        )

        # ==========================================
        # Display wind speed.n
        # ==========================================

        wind_speed = data["wind"]["speed"]

        self.wind_label.setText(
            f"Wind Speed\n{wind_speed} {wind_unit}"
        )

        # ==========================================
        # Display atmospheric pressure.n
        # ==========================================

        pressure = data["main"]["pressure"]

        self.pressure_label.setText(
            f"Atmospheric Pressure\n{pressure} hPa"
        )

    # ==========================================
    # Weather emoji function.o
    # ==========================================

    @staticmethod
    def get_weather_emoji(weather_id):

        if 200 <= weather_id <= 232:
            return "⛈"

        elif 300 <= weather_id <= 321:
            return "🌦"

        elif 500 <= weather_id <= 531:
            return "🌧"

        elif 600 <= weather_id <= 622:
            return "❄"

        elif 701 <= weather_id <= 741:
            return "🌫"

        elif weather_id == 762:
            return "🌋"

        elif weather_id == 771:
            return "💨"

        elif weather_id == 781:
            return "🌪"

        elif weather_id == 800:
            return "☀"

        elif 801 <= weather_id <= 804:
            return "☁"

        else:
            return ""


# ==========================================
# Run the application.o
# ==========================================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    weather_app = WeatherApp()

    weather_app.show()

    sys.exit(app.exec_())
