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
        self.btn_sleep.clicked.connect(self.action_sleep)

        # Style the buttons
        for btn in [self.btn_feed, self.btn_play, self.btn_sleep]:
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #6c5ce7; 
                    color: white; 
                    padding: 10px; 
                    border-radius: 5px;
                    font-weight: bold;
                }
                QPushButton:hover { background-color: #a29bfe; }
                QPushButton:checked { background-color: #00b894; } 
            """)
            btn_layout.addWidget(btn)
        
        self.layout.addLayout(btn_layout)

    def create_label(self, text):
        lbl = QLabel(text)
        lbl.setStyleSheet("color: white;")
        return lbl

    def create_progress_bar(self):
        bar = QProgressBar()
        bar.setRange(0, 100)
        bar.setTextVisible(False)
        bar.setFixedHeight(10)
        bar.setStyleSheet("""
            QProgressBar { border: 2px solid grey; border-radius: 5px; }
            QProgressBar::chunk { background-color: #ff7675; }
        """)
        return bar

    # --- ACTIONS ---

    def action_feed(self):
        # Can't eat while sleeping
        if self.is_sleeping: return
        self.pet.feed()
        self.force_update_ui("assets/eating.png")

    def action_play(self):
        # Can't play while sleeping
        if self.is_sleeping: return
        self.pet.play()
        self.force_update_ui("assets/happy.png")

    def action_sleep(self):
        self.is_sleeping = not self.is_sleeping
        if self.is_sleeping:
            self.btn_sleep.setText("☀️ Wake Up")
            self.update_image("assets/sleeping.png")
        else:
            self.btn_sleep.setText("💤 Sleep")
            self.update_image("assets/idle.png")

    def force_update_ui(self, image_path):
        """Temporarily shows an action image (like eating)"""
        self.update_image(image_path)
        self.update_bars()
        # Disable auto-update for 1 second so we can see the animation
        self.timer.stop()
        QTimer.singleShot(1000, self.resume_game_loop)

    def resume_game_loop(self):
        self.timer.start(500)
        # Run immediately to refresh image
        self.game_loop()

    # --- GAME LOOP ---

    def game_loop(self):
        if not self.pet.is_alive:
            self.timer.stop()
            self.update_image("assets/sad.png")
            QMessageBox.critical(self, "Game Over", "Your bunny ran away!")
            return

        # Now update Math (Only if awake)
        if not self.is_sleeping:
            self.pet.time_step()
        else:
            # Maybe recover health/happiness while sleeping?
            self.pet.health = min(100, self.pet.health + 0.5)

        # Now update Bars
        self.update_bars()

        
        current_image = "assets/idle.png" 

        if self.is_sleeping:
            current_image = "assets/sleeping.png"
        elif self.pet.happiness < 30:
            current_image = "assets/sad.png"
        elif self.pet.hunger > 70:
            current_image = "assets/hungry.png"
        
        self.update_image(current_image)

    def update_bars(self):
        self.hunger_bar.setValue(int(self.pet.hunger))
        self.happy_bar.setValue(int(self.pet.happiness))

        # Warning Text
        if self.pet.hunger > 80:
            self.status_label.setText("⚠ HUNGRY!")
            self.status_label.setStyleSheet("color: #ff6b6b; font-weight: bold; font-size: 16px;")
        elif self.pet.happiness < 20:
            self.status_label.setText("⚠ SAD...")
            self.status_label.setStyleSheet("color: #74b9ff; font-weight: bold; font-size: 16px;")
        else:
            self.status_label.setText(f"Age: {int(self.pet.age)} Days")
            self.status_label.setStyleSheet("color: white; font-size: 14px;")

    def update_image(self, path):
        if os.path.exists(path):
            pixmap = QPixmap(path)
            self.image_label.setPixmap(pixmap.scaled(200, 200, Qt.KeepAspectRatio, Qt.SmoothTransformation))

    def closeEvent(self, event):
        self.pet.save_data()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PetWindow()
    window.show()
    sys.exit(app.exec_())