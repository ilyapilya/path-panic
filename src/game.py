import os
import pygame
from src.maze import Maze
from src.player import Player
from src.settings import SCREEN_H, SCREEN_W, TILE_SIZE

class Game:
    
    def __init__(self):
        self.quit = False
        self.screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
        pygame.set_caption("Path Panic")
        self.clock = pygame.time.Clock()
        self.init_engine()
        self.load_assets()

        self.reset()

    def init_engine(self):
        pass

    def load_assets(self):
        pass

    def reset(self): # Builds maze + player / Resets states
        pass

    def run(self):
        while not self.quit:
            # Pull all incoming events
