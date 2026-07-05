# 🏓 Pong Game

A modern take on the classic Pong game, built with Python's Turtle graphics module — featuring neon visuals, dynamic ball speed, and arcade-style effects.

## Preview

![Pong Game Screenshot](screenshots/gameplay.png)

<!-- Or for a GIF:
![Pong Game Demo](screenshots/gameplay.gif)
-->

## Features
- Two-player paddle controls
- Realistic ball physics with wall and paddle collision
- Ball speed increases with each rally, decreasing on paddle hits
- Neon cyan paddles with yellow flash on hit
- Ball color shifts (white → yellow → red) as speed intensifies
- Fading ball trail effect
- Dashed center line and glowing border for classic arcade feel
- Countdown ("3, 2, 1, GO!") before each serve
- Score tracking with bold monospace scoreboard
- Win screen at 5 points with restart prompt

## Tech Stack
- Python 3
- Turtle graphics library

## Getting Started

### Prerequisites
- Python 3.x installed

### Run it
```bash
git clone https://github.com/your-username/pong-game.git
cd pong-game
python main.py
```

## Controls
| Player | Up | Down |
|--------|----|------|
| Left Paddle (P1) | `W` | `S` |
| Right Paddle (P2) | `Up Arrow` | `Down Arrow` |

## Project Structure
```
pong-game/
├── main.py           # Game loop, screen setup, border, center line, countdown
├── paddle.py         # Paddle class (movement, flash on hit)
├── ball.py           # Ball class (movement, bounce, speed-based color shift)
├── scoreBoard.py      # Score display and win screen
├── screenshots/       # Preview images/GIFs
└── README.md
```

## How It Works
- The ball's `move_speed` decreases by 10% on every paddle bounce, making rallies progressively faster.
- Ball color reflects intensity — white early in a rally, shifting to yellow and then red as it speeds up.
- First to 5 points wins; a win screen displays and prompts a restart.

## What I Learned
- Object-oriented design with Turtle
- Collision detection and directional bounce logic (fixed a bug causing multiple bounces per paddle contact)
- Visual polish techniques within Turtle's constraints — stamps for trails, dynamic coloring, custom shapes

## Future Improvements
- True custom rounded paddle shapes via `register_shape()`
- Sound effects on hit/score
- Single-player mode with AI opponent
- Proper in-game restart (currently exits on click)

## License
MIT
