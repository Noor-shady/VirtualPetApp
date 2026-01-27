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
        if not self.is_alive: return
        self.hunger = max(0, self.hunger - 15)
        self.health = min(100, self.health + 5)
        self.happiness = min(100, self.happiness + 2)

    def play(self):
        if not self.is_alive: return
        self.happiness = min(100, self.happiness + 15)
        self.hunger = min(100, self.hunger + 5) 

    def time_step(self):
        if not self.is_alive: return

        # Natural stat decay
        # Gets hungry slowly
        self.hunger += 0.5
        # Gets bored slowly
        self.happiness -= 0.5
        self.age += 0.01

        if self.hunger >= 90 or self.happiness <= 10:
            self.health -= 1