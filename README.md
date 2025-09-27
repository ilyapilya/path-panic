# path-panic

### ChatGPT Link
https://chatgpt.com/c/68d75be9-be1c-8333-9e61-627a9c87c836

### Project Structure

path-panic/
│
├── README.md              # Project overview, setup instructions
├── requirements.txt       # Dependencies
├── run_game.py            # Entry point to run the game
│
├── assets/                # Game assets (sprites, sounds, fonts)
│   ├── player.png
│   ├── exit.png
│   ├── wall.png
│   └── font.ttf
│
├── src/                  # Game logic & data structures
│   ├── __init__.py
│   ├── maze_generator.py  # Maze creation (DFS/Prim’s)
│   ├── pathfinding.py     # BFS, Dijkstra, A* for shortest path
│   ├── structures.py      # Stack, Queue, etc. (DSA utilities)
│   └── settings.py        # Global constants (screen size, colors, etc.)
│
├── ui/                    # Pygame rendering & UI
│   ├── __init__.py
│   ├── game.py            # Core game loop (pygame)
│   ├── player.py          # Player movement logic
│   ├── enemy.py           # (Optional stretch feature: chasing enemy)
│   ├── hud.py             # Timer, score, hint button
│   └── screens.py         # Start screen, game over screen
│
└── tests/                 # Quick test scripts for DSA correctness
    ├── test_maze.py
    ├── test_pathfinding.py
    └── test_structures.py
