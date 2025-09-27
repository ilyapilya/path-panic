import random
import pygame
from src.settings import TILE_SIZE, COLORS, GRID_W, GRID_H

class Maze:
    
    def __init__(self, w = GRID_W, h = GRID_H):
        # check for grid parameter validity
        assert w % 2 == 1 and h % 2 == 1, "Grid dimensions must be odd"
        self.w = w
        self.h = h
        self.grid = [[1 for _ in range(w)] for _ in range(h)]
        self.start = (1, 1)
        self.exit = (w - 2, h - 2
        self.generate()

    def generate(self):
        stack = Stack()
        
                