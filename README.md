# Whack-a-Zombie

A 2D Whack-a-Mole style game built with Pygame where players score points by clicking randomly spawning zombies with a hammer.

## Tech Stack

- **Language:** Python
- **Library:** Pygame

## Features

- Zombies spawn at random positions on a timed interval
- Click-to-hit mechanics with hammer animation
- Hit and miss tracking with real-time score display
- Audio integration for game feedback
- FPS-capped rendering at 30fps

## Project Structure

```
├── main.py              # Game entry point
├── component/
│   ├── game_stats.py    # Score and stat tracking
│   ├── zombie_head.py   # Enemy sprite
│   ├── hammer.py        # Player hammer animation
│   └── spawn_data.py    # Spawn position configuration
├── img/                 # Game images and background
└── audio/               # Sound files
```

## Getting Started

### Prerequisites

- Python >= 3.8
- Pygame

### Installation

```bash
pip install pygame
```

### Running

```bash
python main.py
```

## Game Configuration

| Parameter | Value |
|-----------|-------|
| Screen resolution | 1080 x 750 |
| FPS cap | 30 |
| Spawn interval | 1–3 seconds (random) |
| Points per hit | 10 |
