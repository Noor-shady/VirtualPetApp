import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel, QPushButton, 
                             QVBoxLayout, QHBoxLayout, QWidget, QProgressBar, QMessageBox)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QPixmap

# Import the custom logic
from src.pet_logic import VirtualPet

class PetWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Now initialize the Logic
        self.pet = VirtualPet() 
        # Track if the pet is asleep
        self.is_sleeping = False
        
        self.setWindowTitle("My Virtual Bunny")
        self.setFixedSize(320, 500)
        # Dark background base
        self.setStyleSheet("background-color: #2b2b2b;")

        # Load Styles
        self.load_styles()

        self.init_ui()

        # Start Game Loop (Runs every 500ms for snappier updates)
        self.timer = QTimer()
        self.timer.timeout.connect(self.game_loop)
        self.timer.start(500) 

    def load_styles(self):
        if os.path.exists("src/styles.qss"):
            with open("src/styles.qss", "r") as f:
                self.setStyleSheet(f.read())

    def init_ui(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)