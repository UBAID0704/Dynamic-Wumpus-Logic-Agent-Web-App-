#  Wumpus World AI – Intelligent Grid Exploration Game

An interactive **AI-based Wumpus World simulation** built with **Flask (Python)** and a modern **HTML/CSS/JavaScript UI**.  
The agent explores a hidden dangerous world, avoids hazards, and tries to find the hidden gold using percept-based reasoning and movement.

---

## 🌍 Live Concept

In this world:
- 💀 Pits are deadly traps
- 👾 Wumpus is a hidden monster
- 💰 Gold is the ultimate goal
- 🤖 The agent explores step by step

Your goal: **Reach the gold without dying**

---

## ✨ Key Features

- 🎲 Fully random world generation (Pits, Wumpus, Gold)
- 📏 Dynamic grid size (3x3 up to 10x10+)
- 🤖 Manual + Auto agent movement
- 👁️ Real-time percept system:
  - 💨 Breeze → near pit
  - 👃 Stench → near Wumpus
- 🧭 Live exploration tracking (visited cells)
- 📊 Live dashboard (status, steps, percepts)
- 🏆 Win / Lose detection system
- ⚡ Instant UI updates using Flask API

---

## 🧠 How It Works

The system follows a simple AI simulation loop:

1. A random safe environment is generated
2. Agent starts at a safe location
3. Each move updates:
   - Position
   - Percepts
   - Game state
4. Game ends when:
   - 💰 Gold is found → WIN
   - 💀 Pit/Wumpus → LOSS
   - Entire grid explored → COMPLETE

---

## 🛠️ Tech Stack

- **Backend:** Flask (Python)
- **Frontend:** HTML, CSS, JavaScript
- **Logic:** Randomized AI environment simulation
- **Communication:** REST API (JSON-based)

---

## 📁 Project Structure
- app.py → Flask backend (game logic + APIs)
- index.html → Frontend UI (grid + controls)


---

## 🚀 How to Run

### 1️⃣ Install Flask
bash
- pip install flask
### 2️⃣ Run the server
python app.py
### 3️⃣ Open in browser
http://127.0.0.1:5000
## 🎮 Controls
- ⬆️ Move Up
- ⬇️ Move Down
- ⬅️ Move Left
- ➡️ Move Right
##🤖 Auto Explore
-🔄 Reset Game
-📏 Change Grid Size
-🏆 Goal of the Game

### Help the agent:

- Avoid dangers 💀👾
- Use percept clues intelligently
- Find the gold 💰 safely

## 👨‍💻 Author

Developed by Ubaid
