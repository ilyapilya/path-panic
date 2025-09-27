# src/settings.py
TILE_SIZE = 24          # px per cell

# keeping grid height / width odd to allow walls between cells
GRID_W = 21             
GRID_H = 15             

SCREEN_W = TILE_SIZE * GRID_W
SCREEN_H = TILE_SIZE * GRID_H
FPS = 60

COLORS = {
    'BG': (20, 20, 20),
    'WALL': (40, 40, 40),
    'PATH': (200, 200, 200),
    'PLAYER': (60, 180, 75),
    'EXIT': (200, 60, 60),
    'HINT': (255, 215, 0)
}
