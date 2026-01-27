# My Virtual Bunny

A desktop virtual pet application built with Python and PyQt5. This application features a persistent bunny character that lives on your desktop, requiring care through feeding, playing, and managing sleep schedules. The pet continues to age and keeps its stats saved even after the application is closed.

## Table of Contents
1. [Features](#features)
2. [Prerequisites](#prerequisites)
3. [Installation](#installation)
4. [How to Run](#how-to-run)
5. [Project Structure](#project-structure)
6. [Customization Guide](#customization-guide)
7. [Troubleshooting](#troubleshooting)

## Features
* **Real-Time Stat Tracking:** Hunger and Happiness levels decay over time, requiring user interaction.
* **Smart State System:** The visual appearance changes automatically based on status (e.g., begging when hungry, hiding when sad).
* **Persistence:** Auto-save functionality preserves the pet's age and stats when the window is closed.
* **Sleep Mode:** A toggleable sleep state that pauses hunger decay and regenerates health.
* **Animations:** Temporary animation states for actions like feeding and playing.
* **Dark Mode UI:** Styled with a clean, dark-themed interface using QSS (Qt Style Sheets).

## Prerequisites
To run this application, you need to have **Python 3.x** installed on your system.

You also need the **PyQt5** library for the graphical interface.

## Installation

1.  **Clone or Download the Repository**
    Ensure you have the project folder `VirtualPetApp` on your computer.

2.  **Install Dependencies**
    Open your terminal or command prompt, navigate to the project folder, and run the following command:
    ```bash
    pip install PyQt5
    ```

## How to Run
1.  Navigate to the project directory in your terminal:
    ```bash
    cd VirtualPetApp
    ```
2.  Execute the main script:
    ```bash
    python main.py
    ```
    (On some macOS or Linux systems, you may need to use `python3 main.py`)

## Project Structure
The project is organized into modular components to separate logic from visuals.

VirtualPetApp/
│
├── assets/                 # Storage for image files
│   ├── idle.png
│   ├── eating.png
│   ├── happy.png
│   ├── hungry.png
│   ├── sad.png
│   └── sleeping.png
│
├── src/                    # Source code package
│   ├── __init__.py         # Package initialization
│   ├── pet_logic.py        # Backend logic (Math, Stats, Save/Load)
│   └── styles.qss          # CSS-like styling for the interface
│
├── main.py                 # Entry point (GUI and Window setup)
├── pet_save.json           # Auto-generated save file (created after first run)
└── README.md               # Documentation

## Customization Guide
You can change the appearance of the pet by replacing the images in the `assets` folder. For the best results, use PNG images with transparent backgrounds.

### Required Image Assets
Ensure your images match these filenames exactly:

* **idle.png**: Standard state (e.g., sitting or loafing).
* **hungry.png**: Displayed when Hunger is above 70%.
* **sad.png**: Displayed when Happiness is below 30% or if the pet runs away.
* **eating.png**: Displayed briefly when the Feed button is clicked.
* **happy.png**: Displayed briefly when the Play button is clicked.
* **sleeping.png**: Displayed when Sleep mode is active.

### Modifying Stats
To change game difficulty (e.g., how fast hunger grows), open `src/pet_logic.py` and modify the `time_step` method:

 Example: Increase hunger faster
self.hunger += 0.5  # Change this value to adjust difficulty

## Troubleshooting

**Issue: "ModuleNotFoundError: No module named 'PyQt5'"**
* **Solution:** You have not installed the required library. Run `pip install PyQt5` in your terminal.

**Issue: Images are missing or showing text labels.**
* **Solution:** Ensure your image files are placed inside the `assets` folder and are named exactly as listed in the Customization Guide.

**Issue: The app creates a file named pet_save.json.**
* **Note:** This is normal. This file stores your pet's data so it can be loaded next time. If you want to restart the game completely, delete this file.
EOF