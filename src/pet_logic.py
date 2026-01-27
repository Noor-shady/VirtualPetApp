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

        if self.health <= 0:
            self.is_alive = False
            self.health = 0

        # Clamp values to stay between 0 and 100
        self.hunger = min(100, max(0, self.hunger))
        self.happiness = min(100, max(0, self.happiness))

    def save_data(self):
        """Saves current stats to a JSON file."""
        data = {
            "name": self.name,
            "hunger": self.hunger,
            "happiness": self.happiness,
            "health": self.health,
            "age": self.age,
            "is_alive": self.is_alive
        }
        try:
            with open("pet_save.json", "w") as f:
                json.dump(data, f)
                print("Game Saved!")
        except Exception as e:
            print(f"Error saving game: {e}")

    def load_data(self):
        """Loads stats from the JSON file if it exists."""
        if os.path.exists("pet_save.json"):
            try:
                with open("pet_save.json", "r") as f:
                    data = json.load(f)
                    self.name = data.get("name", "Bunny")
                    self.hunger = data.get("hunger", 50)
                    self.happiness = data.get("happiness", 50)
                    self.health = data.get("health", 100)
                    self.age = data.get("age", 0)
                    self.is_alive = data.get("is_alive", True)
                    print("Save file loaded successfully!")
            except Exception as e:
                print(f"Save file corrupted or unreadable: {e}")