import json
import os

class VirtualPet:
    def __init__(self, name="Bunny"):
        self.name = name
        # 0 = Full, 100 = Starving
        self.hunger = 50
        self.happiness = 50
        self.health = 100
        self.age = 0
        self.is_alive = True
        
        # Try to load existing data immediately
        self.load_data()

    def feed(self):