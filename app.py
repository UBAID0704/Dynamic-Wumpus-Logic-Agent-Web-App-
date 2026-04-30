from flask import Flask, jsonify, send_file
import random

app = Flask(__name__)

ROWS = 5
COLS = 5


def create_game():
    game = {
        "agent": [0, 0],
        "pits": set(),
        "wumpus": None,
        "gold": None,
        "visited": set(),
        "steps": 0,
        "status": "Running"
    }

    # ---------------- PITS ----------------
    while len(game["pits"]) < 3:
        r, c = random.randint(0, ROWS - 1), random.randint(0, COLS - 1)
        if (r, c) != (0, 0):
            game["pits"].add((r, c))

    # ---------------- WUMPUS ----------------
    while True:
        r, c = random.randint(0, ROWS - 1), random.randint(0, COLS - 1)
        if (r, c) not in game["pits"]:
            game["wumpus"] = (r, c)
            break

    # ---------------- GOLD ----------------
    while True:
        r, c = random.randint(0, ROWS - 1), random.randint(0, COLS - 1)
        if (r, c) not in game["pits"] and (r, c) != game["wumpus"]:
            game["gold"] = (r, c)
            break

    # ---------------- RANDOM SAFE AGENT START ----------------
    while True:
        r, c = random.randint(0, ROWS - 1), random.randint(0, COLS - 1)

        if (
            (r, c) not in game["pits"] and
            (r, c) != game["wumpus"] and
            (r, c) != game["gold"]
        ):
            game["agent"] = [r, c]
            game["visited"].add((r, c))
            break

    return game


game = create_game()


# ---------------- PERCEPTS ----------------
def get_percepts(r, c):
    percepts = []

    for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < ROWS and 0 <= nc < COLS:
            if (nr, nc) in game["pits"]:
                percepts.append("💨 Breeze")
            if (nr, nc) == game["wumpus"]:
                percepts.append("👃 Stench")

    return list(set(percepts))


# ---------------- ROUTES ----------------
@app.route("/")
def home():
    return send_file("index.html")


@app.route("/state")
def state():
    return jsonify(get_state())


@app.route("/set_size/<int:r>/<int:c>")
def set_size(r, c):
    global ROWS, COLS, game
    ROWS = max(3, min(10, r))
    COLS = max(3, min(10, c))
    game = create_game()
    return jsonify({"status": "updated"})


@app.route("/reset")
def reset():
    global game
    game = create_game()
    return jsonify({"status": "reset"})


@app.route("/move/<direction>")
def move(direction):
    if game["status"] != "Running":
        return jsonify(get_state())

    r, c = game["agent"]

    if direction == "up":
        r -= 1
    elif direction == "down":
        r += 1
    elif direction == "left":
        c -= 1
    elif direction == "right":
        c += 1

    if not (0 <= r < ROWS and 0 <= c < COLS):
        return jsonify(get_state())

    game["agent"] = [r, c]
    game["visited"].add((r, c))
    game["steps"] += 1

    if (r, c) in game["pits"]:
        game["status"] = "💀 Fell into Pit"
    elif (r, c) == game["wumpus"]:
        game["status"] = "💀 Killed by Wumpus"
    elif (r, c) == game["gold"]:
        game["status"] = "🏆 YOU FOUND THE GOLD!"
    elif len(game["visited"]) == ROWS * COLS:
        game["status"] = "🏁 Exploration Complete"

    return jsonify(get_state())


@app.route("/auto")
def auto():
    if game["status"] != "Running":
        return jsonify(get_state())

    r, c = game["agent"]

    moves = [(r+1,c), (r-1,c), (r,c+1), (r,c-1)]
    valid = [(x,y) for x,y in moves if 0 <= x < ROWS and 0 <= y < COLS]

    if valid:
        nr, nc = random.choice(valid)

        game["agent"] = [nr, nc]
        game["visited"].add((nr, nc))
        game["steps"] += 1

        if (nr, nc) in game["pits"]:
            game["status"] = "💀 Fell into Pit"
        elif (nr, nc) == game["wumpus"]:
            game["status"] = "💀 Killed by Wumpus"
        elif (nr, nc) == game["gold"]:
            game["status"] = "🏆 YOU FOUND THE GOLD!"

    return jsonify(get_state())


# ---------------- STATE ----------------
def get_state():
    cells = []
    ar, ac = game["agent"]

    for r in range(ROWS):
        for c in range(COLS):

            cell = {
                "visited": (r, c) in game["visited"],
                "agent": (r, c) == (ar, ac),
                "danger": False,
                "gold": (r, c) == game["gold"],
                "label": ""
            }

            if game["status"] != "Running":
                if (r, c) in game["pits"]:
                    cell["danger"] = True
                    cell["label"] = "💀"
                elif (r, c) == game["wumpus"]:
                    cell["danger"] = True
                    cell["label"] = "👾"
                elif (r, c) == game["gold"]:
                    cell["label"] = "💰"

            elif cell["agent"]:
                cell["label"] = "🤖"
            elif cell["visited"]:
                cell["label"] = "✓"
            elif (r, c) == game["gold"]:
                cell["label"] = "💰"

            cells.append(cell)

    return {
        "cells": cells,
        "rows": ROWS,
        "cols": COLS,
        "percepts": get_percepts(ar, ac),
        "steps": game["steps"],
        "status": game["status"]
    }


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)