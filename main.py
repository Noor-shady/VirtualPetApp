import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel, QPushButton, 
                             QVBoxLayout, QHBoxLayout, QWidget, QProgressBar, QMessageBox)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QPixmap, QIcon

# Import my custom logic
# Ensure my folder has an empty __init__.py for this to work
from src.pet_logic import VirtualPet

class PetWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Initialize the Logic
        self.pet = VirtualPet()