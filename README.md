<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/pygame-2.x-green.svg" alt="Pygame">
  <img src="https://img.shields.io/badge/license-MIT-yellow.svg" alt="License">
</p>

# Snake Game

A classic Snake game built with Python and Pygame.

## Demo

```
┌──────────────────────────────┐
│ Score: 30                    │
│                              │
│    ┌──┬──┬──┐                │
│    │  │  │  │                │
│    └──┴──┴──┘                │
│         ●●●                  │
│         ●                    │
│         ●●●                  │
│                              │
│              ■               │
│                              │
│   GAME OVER                  │
│   Score: 30                  │
│   R - Restart   Q - Quit     │
└──────────────────────────────┘
```

## Quick Start

```bash
# Install dependency
pip install pygame

# Run the game
python snake_game.py
```

## Controls

| Key | Action |
|-----|--------|
| Arrow keys / WASD | Move the snake |
| R | Restart after game over |
| Q | Quit after game over |

> The snake cannot reverse direction (e.g. pressing Left while moving Right is ignored).

## Game Rules

| Rule | Detail |
|------|--------|
| Grid | 20 × 20 |
| Initial length | 3 segments, center of grid, moving right |
| Food | Spawns randomly on unoccupied cells |
| Scoring | +10 points per food eaten |
| Speed | Constant 12 FPS |
| Game over | Hitting a wall or the snake's own body |

## Project Structure

```
snake_game.py          # Main game (single file)
```

### Architecture

```
├── Constants      Grid size, colors, FPS, key bindings
├── Snake          Body state, movement, growth, collision detection
├── Food           Random spawning (avoids snake body)
└── Game           Main loop: input → update → render
```

| Class | Responsibility |
|-------|---------------|
| `Snake` | Manages body segments, direction, move/grow/collision logic |
| `Food` | Spawns at a random free cell each time it's eaten |
| `Game` | Handles pygame lifecycle, input, game loop, and rendering |

### Color Palette

| Element | RGB |
|---------|-----|
| Background | `(20, 20, 20)` |
| Grid lines | `(40, 40, 40)` |
| Snake body | `(0, 200, 80)` |
| Snake head | `(0, 255, 100)` |
| Food | `(255, 60, 60)` |
| Text | `(220, 220, 220)` |

## Customization

All configurable parameters are at the top of [snake_game.py](snake_game.py):

| Parameter | Default | Description |
|-----------|---------|-------------|
| `CELL_SIZE` | `30` | Pixel size of each grid cell |
| `GRID_COLS` | `20` | Number of columns |
| `GRID_ROWS` | `20` | Number of rows |
| `FPS` | `12` | Game speed (higher = faster) |
| `COLOR_*` | see above | Custom color values |

## License

MIT
