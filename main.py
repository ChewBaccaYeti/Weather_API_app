import sys
import requests
from PyQt5.QtWidgets import (
    QApplication, 
    QLabel, 
    QLineEdit, 
    QPushButton, 
    QVBoxLayout,
    QWidget, 
)
from PyQt5.QtCore import Qt


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__() # constructor
        self.city_label = QLabel("Enter city name: ", self)
        self.city_input = QLineEdit(self) # target
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temperature_lable = QLabel("70 F", self)
        self.emoji_label = QLabel("☀️", self)
        self.description_label = QLabel("Sunny", self)
        
    def initUI(self):
        self.setWindowTitle("Wheather App") # app Label

        vbox = QVBoxLayout()
        
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_lable)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)


        self.setLayout(vbox)
        
        self.city_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.city_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.temperature_lable.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.description_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show() # invoke window app
    sys.exit(app.exec_()) # keep window executable