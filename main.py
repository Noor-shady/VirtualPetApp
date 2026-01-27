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
        
        self.layout = QVBoxLayout()
        self.central_widget.setLayout(self.layout)

        # --- Image Area ---
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setMinimumHeight(220)
        self.update_image("assets/idle.png") 
        self.layout.addWidget(self.image_label)

        # --- Stats Area ---
        self.status_label = QLabel(f"Age: {int(self.pet.age)} Days")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("color: white; font-size: 14px; font-weight: bold;")
        self.layout.addWidget(self.status_label)

        # Hunger Bar
        self.layout.addWidget(self.create_label("Hunger:"))
        self.hunger_bar = self.create_progress_bar()
        self.layout.addWidget(self.hunger_bar)

        # Happiness Bar
        self.layout.addWidget(self.create_label("Happiness:"))
        self.happy_bar = self.create_progress_bar()
        self.layout.addWidget(self.happy_bar)

        self.layout.addSpacing(20)

        # --- Buttons Area ---
        btn_layout = QHBoxLayout()
        
        self.btn_feed = QPushButton("🥕 Feed")
        self.btn_feed.clicked.connect(self.action_feed)
        
        self.btn_play = QPushButton("🎾 Play")
        self.btn_play.clicked.connect(self.action_play)
        
        self.btn_sleep = QPushButton("💤 Sleep")
        self.btn_sleep.setCheckable(True)