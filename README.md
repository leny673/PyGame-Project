# Prerequisites & Setup

## Prerequisites

Before you can play the game, ensure that you have **Python 3.x** installed on your system and the required Python libraries. If you don’t already have Python installed, follow the steps below to set it up on your operating system.

### Step 1: Installing Python

- **Windows:**  
  1. **Go to the official Python website:** [https://www.python.org/downloads/](https://www.python.org/downloads/)  
  2. Click to download the standalone installer **Python 3.x.x** for Windows.  
  3. **Run the downloaded installer** (e.g., `python-3.x.x.exe`).  
  4. **Crucial Step:** On the first screen of the installer, you **MUST** check the boxes at the very bottom.  
  5. Select **Customize installation** (Make sure **ALL** boxes are checked), then click **Next**.  
  6. In **Advanced Options**, select **Install Python 3.x for all users**, then click **Install**.  
  7. **Verify installation:** Open a new **Command Prompt** or **PowerShell** window and run:  
     ```bash
     python --version
     ```  
     You should see the installed version number (e.g., `Python 3.x.x`).

- **macOS:**  
  1. Open **Terminal**.  
  2. Check if Python 3 is already installed by running:  
     ```bash
     python3 --version
     ```  
  3. If not installed, download it from [https://www.python.org/downloads/](https://www.python.org/downloads/) and follow the installation instructions.

### Step 2: Installing Required Libraries

- **Required Libraries**: The game uses the following Python libraries and are required to run smoothly:
  - `pygame`: A set of Python modules used for game development, handling graphics, sound, and user input.
  - `pickle`: For saving and loading game data.
  - `random`: For generating random numbers, used in gameplay elements like collectible spawn rates.
  - `os`: For interacting with the operating system, like file management and path handling.
  - `sys`: For interacting with the operating system and controlling the behavior of your Python program at a system level.

To install the required libraries, open a terminal (Command Prompt or PowerShell on Windows, Terminal on macOS or Linux) and install the necessary Python libraries by running the following command:
```bash
pip install <library_name>
```

> **Note:** `pickle`, `random`, `os`, and `sys` are part of Python's standard library and **should not** require installation via `pip`. These should already be available with your Python installation. **Do run**:
```bash
pip install pygame
```
or 
```bash
pip install pygame-ce
```

## Setting Up the Game

### Step 1: Download the Game
Download the game files from the repository or extract them from the provided zip folder.
Run the following to clone the main repository:
```bash
git clone https://github.com/leny673/pygame-project.git
```
### Step 2: Navigate to the folder
```bash
cd pygame-project
```
Ensure that the following files are in the same directory and following hierarchy:
- ``_media`` - Folder containing visuals of the project displayed in this README file
- ``assets`` - Folder containing subfolders: 
  - ``audio`` for audio files  
  - ``sprites`` for sprite files
- ``modules``  - Folder containing class/function files
- ``gameOne.py`` - "Princess's Ball Frenzy"
- ``gameTwo.py`` - "Skyfall Fetch"
- ``mainMenu.py`` - Main Menu
- ``README.md`` - Current File
### Step 3: Run the Game
Open a terminal (Command Prompt or PowerShell on Windows, Terminal on macOS or Linux).

**Run the main game:**
- **Windows:**
    ```bash
    python mainMenu.py
    ```
- **macOS / Linux:**
    ```bash
    python3 mainMenu.py
    ```

This will launch the Main Menu of the game, where you can select one of the mini-games to play or quit the game.

---

# mainMenu.py

![Main Menu Screenshot/GIF](./_media/main_menu.gif)

## Description
The Main Menu is the starting point of the game, providing the player with the option to start one of the mini-games or quit the application. This menu features interactive buttons and background music to enhance the user experience.

### Options
- **Play Princess's Ball Frenzy**: Launches the Princess's Ball Frenzy game.
- **Play Skyfall Fetch**: Launches the Skyfall Fetch game.
- **Quit**: Exits the game and closes the application.

## Game Features
- **Player Movement**: Use the keyboard to control the player's movement.
- **Dynamic Difficulty**: As the player progresses in the game, both enemies and collectibles speed up.
- **Collectible Spawn Rarities**: Collectibles in the game spawn with different rarities. Each collectible has a defined weight, influencing how frequently they appear in the game.
- **High Score Tracking**: The game saves and displays the highest score achieved.

---

# gameOne.py - Princess's Ball Frenzy

![Game One Screenshot/GIF](./_media/game_one.gif)

## Description
Join Princess, a playful pup, on a day on the beach! As Princess, your mission is to collect the toy balls thrown across the sandy shores—each color worth a different amount of points. But be careful—Peanut, the mischievous dog, is on your tail! The more points you rack up sends Peanut into overdrive and the speed of the game increases, challenging your reflexes and timing!

## Gameplay
- **Objective**: Collect as many toy balls as possible to earn points while avoiding the one enemy.
- **Controls**:
  - Use the arrow keys or WASD to move the player.
    - "A" or Left Arrow to move left.
    - "D" or Right Arrow to move right.
  - "W", Up Arrow, or SPACE to jump.
  - Press "B" to trigger a sound effect.
  - ESC key to quit the game at any time.
  
### Scoring System
- Each colored ball is worth a different amount of points:
  - **Red ball**: 1 points, 50% spawn chance
  - **Orange ball**: 2 points, 30% spawn chance
  - **Blue ball**: 3 points, 15% spawn chance
  - **Green ball**: 5 points, 5% spawn chance
- Enemy and collectibles speed up as the player collects more points, increasing the challenge.

---

# gameTwo.py - Skyfall Fetch

![Game Two Screenshot/GIF](./_media/game_two.gif)

## Description
Get ready for freefall with Princess as she jumps from a helicopter into the sky! In this daring adventure, your goal is to collect as many floating toy balls as you can—each one worth valuable points. But it’s not all fun and games up there! Peanut, now in super-powered form, is flying toward Princess, determined to stop her from collecting her favorite toys.

The higher your score, the more intense the chase becomes as Peanut zooms toward you with increasing speed. Can you keep your cool and continue collecting while avoiding Peanut’s relentless pursuit? Time your movements carefully and stay ahead in this sky-high chase!

## Gameplay
- **Objective**: Collect as many toy balls as possible to earn points while avoiding the many spawning enemies.
- **Controls**:
  - Use the arrow keys or WASD to move the player.
    - "A" or Left Arrow to move left.
    - "D" or Right Arrow to move right.
  - Press "B" to trigger a sound effect.
  - ESC key to quit the game at any time.
  
### Scoring System
- Each colored ball is worth a different amount of points:
  - **Red ball**: 10 points, 50% spawn chance
  - **Blue ball**: 20 points, 30% spawn chance
  - **Green ball**: 30 points, 15% spawn chance
  - **Yellow ball**: 50 points, 5% spawn chance
- Enemy and collectibles speed up as the player collects more points, increasing the challenge.

---

# Credits
## Audio:
- "JumpAndRun8Bit.ogg"
  - Used in: Main Menu
  - Source: https://opengameart.org/content/jump-and-run-8-bit
- "JumpSound.wav"
  - Used in: Skyfall Fetch, Princess's Ball Frenzy
  - Source: https://opengameart.org/content/platformer-jumping-sounds
- "JumpAndRunTropicalMix.ogg"
  - Used in: Princess's Ball Frenzy
  - Source: https://opengameart.org/content/jump-and-run-tropical-mix
- "FreeFall.mp3"
  - Used in: Skyfall Fetch
  - Source: https://opengameart.org/content/free-fall
- "HelicopterSound.ogg" (Trimmed)
  - Used in: Skyfall Fetch
  - Source: https://opengameart.org/content/helicopter-sfx
  - Note: The audio was trimmed for use in the game.
## Sprites:
- "blue_ball.png",  "green_ball.png", "orange_ball.png", "blue_ball.png"
  - Used in: Skyfall Fetch, Princess's Ball Frenzy
  - Source: https://www.target.com/p/kong-squeakair-tennis-ball-dog-toy/-/A-90043121?preselect=11065662#lnk=sametab
- "gamebackground.jpg"
  - Used in: Princess's Ball Frenzy
  - Source: https://indonesian-recipes.com/download/2030-version.html
- "gamebackground_2.jpg"
  - Used in: Skyfall Fetch
  - Source: https://opengameart.org/content/seamless-sky-backgrounds-simplesky-blue03-512x512png
- "helicopter.png" (Edited)
  - Used in: Skyfall Fetch
  - Source: https://www.clipartkey.com/view/mThhTx_uh-60-blackhawk-side-view/
  - Note: The image was edited for use in the game.