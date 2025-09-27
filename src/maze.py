import random
import pygame
from src.settings import TILE_SIZE, COLORS, GRID_W, GRID_H
from src.structures import Stack, Queue, PriorityQueue

class Maze:
    
    def __init__(self, w = GRID_W, h = GRID_H):
        # check for grid parameter validity
        assert w % 2 == 1 and h % 2 == 1, "Grid dimensions must be odd"
        self.w = w
        self.h = h
        self.grid = [[1 for _ in range(w)] for _ in range(h)]
        self.start = (1, 1)
        self.exit = (w - 2, h - 2)
        self.generate()

    def generate(self):
        s = Stack()
        s.push(self.start)

        while not s.is_empty():
            top = s.pop()
            # find candidate neighbors that are two steps away and still walls
            candidates = []
            for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
                nx, ny = top[0] + dx, top[1] + dy

                if 0 <= nx < self.w and 0 <= ny < self.h and self.grid[ny][nx] == 1:
                    candidates.append((nx, ny))
            
            if candidates >= 1:
                rand = random.choice(candidates)

                # remove wall between current cell and candidate
                wall_between = (top[0] + rand[0]) // 2, (top[1] + rand[1]) // 2 # test

                self.grid[wall_between[1]][wall_between[0]] = 0 # test

            else: # if no candidates, pop stack / backtrack
                s.pop() # test

        if not self.grid[self.exit[0]][self.exit[1]] == 0 and not self.grid[self.start[0]][self.start[1]] == 0:
            raise ValueError("Start / end shouldn't be a wall")

    
    def draw(self, screen):
        pass


