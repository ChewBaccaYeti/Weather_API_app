import json
import os
import sys

import requests
from dotenv import load_dotenv
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

load_dotenv()

API_KEY = os.getenv("API_KEY")


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()  # constructor
        self.city_label = QLabel("Enter city name: ", self)
        self.city_input = QLineEdit(self)  # target
        self.get_weather_button = QPushButton(self)
        self.temperature_label = QLabel(self)
        self.description_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.details_label = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")
        self.setMinimumSize(380, 520)
        self.resize(480, 620)

        vbox = QVBoxLayout()
        vbox.setContentsMargins(32, 24, 32, 24)
        vbox.setSpacing(16)

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.description_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.details_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.city_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.description_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.details_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.description_label.setObjectName("description_label")
        self.emoji_label.setObjectName("emoji_label")
        self.details_label.setObjectName("details_label")
        self.get_weather_button.setText("Get Weather")
        self.city_input.setPlaceholderText("e.g. Paris,FR")

        self.setStyleSheet("""
                        QLabel, QPushButton{
                            font-family: calibri;
                        }
                        QLabel#city_label{
                            font-size: 40px;
                            font-style: italic;
                        }
                        QLineEdit#city_input{
                            font-size: 40px;
                            min-height: 48px;
                        }
                        QPushButton#get_weather_button{
                            font-size: 30px;
                            font-weight:bold;
                            min-height: 48px;
                        }
                        QLabel#temperature_label{
                            font-size: 75px;
                        }
                        QLabel#description_label{
                            font-size: 30px;
                        }
                        QLabel#emoji_label{
                            font-size: 100px;
                        }
                        QLabel#details_label{
                            font-size: 20px;
                        }
                        """)
        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        if not API_KEY:
            self.display_error(
                "Set your OpenWeather API key in the API_KEY environment variable."
            )
            return

        city = self.city_input.text().strip()
        if not city:
            self.display_error("Enter a city name:")
            return

        try:
            coordinates_response = requests.get(
                "https://api.openweathermap.org/geo/1.0/direct",
                params={"q": city, "limit": 1, "appid": API_KEY},
                timeout=10,
            )
            coordinates_response.raise_for_status()
            locations = coordinates_response.json()
            if not locations:
                self.display_error(f"City not found: {city}")
                return

            location = locations[0]
            weather_response = requests.get(
                "https://api.openweathermap.org/data/2.5/weather",  # convert lat & lon
                params={
                    "lat": location["lat"],
                    "lon": location["lon"],
                    "appid": API_KEY,
                    "units": "metric",
                },
                timeout=10,
            )
            weather_response.raise_for_status()
            self.display_weather(weather_response.json())
        except requests.HTTPError as error:
            status_code = (
                error.response.status_code if error.response is not None else None
            )
            match status_code:
                case 400:
                    message = (
                        "The weather service rejected the request. Check the city name."
                    )
                case 401:
                    message = "The API key is invalid or not active yet."
                case 403:
                    message = "The API key does not have access to this service."
                case 404:
                    message = "The requested location or weather data was not found."
                case 429:
                    message = "The API request limit has been reached. Try again later."
                case 500 | 502 | 503 | 504:
                    message = "The weather service is temporarily unavailable. Try again later."
                case _:
                    message = (
                        f"The weather service returned an HTTP error ({status_code})."
                    )
            self.display_error(message)
        except requests.Timeout:
            self.display_error(
                "The request timed out. Check your connection and try again."
            )
        except requests.ConnectionError:
            self.display_error(
                "Could not connect to the weather service. Check your internet connection."
            )
        except requests.exceptions.JSONDecodeError:
            self.display_error("The weather service returned an invalid response.")
        except requests.RequestException as error:
            self.display_error(f"Could not retrieve weather: {error}")

    def display_error(self, message):
        QMessageBox.warning(self, "Weather App", message)
        self.emoji_label.clear()
        self.description_label.clear()

    def display_weather(self, data):
        temperature_c = data["main"]["temp"]
        temperature_f = temperature_c * 9 / 5 + 32
        weather_id = data["weather"][0]["id"]
        weather = data["weather"][0]
        wind_speed = data["wind"]["speed"]
        humidity = data["main"]["humidity"]

        self.temperature_label.setText(f"{temperature_c:.0f}°C / {temperature_f:.0f}°F")
        self.description_label.setText(weather["description"].capitalize())
        self.details_label.setText(
            f"Wind: {wind_speed:.1f} m/s  |  Humidity: {humidity}%"
        )
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        print(json.dumps(data, indent=2))
    
    @staticmethod
    def get_weather_emoji(weather_id):
        if 200 <= weather_id <= 223:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 531:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "❄️"
        elif 701 <= weather_id <= 741:
            return "🌫️"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 781:
            return "🌪️"
        elif weather_id == 800:
            return "☀️"
        elif 801 <= weather_id <= 804:
            return "☁️"
        else:
            return ""

if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()  # invoke window app
    sys.exit(app.exec_())  # keep window executable
