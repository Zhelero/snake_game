# 🐍 Snake Game

A classic Snake game built with Python and Pygame. Features a main menu, difficulty settings, pause, and game over screen.

## Features

- Three difficulty levels: Easy / Medium / Hard (controls snake speed)
- Pause and resume with `P`
- Restart from game over screen with `R`
- Collision detection: walls and self-collision
- Score counter

## Controls

| Key | Action |
|-----|--------|
| ← → ↑ ↓ | Move snake |
| P | Pause / Resume |
| R | Restart (after game over) |

## Requirements

- Python 3.8+
- Pygame

## Installation

```bash
git clone https://github.com/Zhelero/snake-game
cd snake-game
pip install pygame
python snake.py
```

## Project Structure

```
snake-game/
└── snake.py       # Main game file
```

## Screenshots
![Game menu](screens/Snake_menu.JPG)
![Game](screens/Snake_game.JPG)


## Roadmap

- [ ] High score persistence
- [ ] Animated food
