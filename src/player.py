from src.structures import Stack, Queue, PriorityQueue
from src.maze import Maze
from src.settings import TILE_SIZE, COLORS
import pygame
from typing import Tuple


class Player:
    
    def __init__(self, maze : Maze):
        self.start_pos = maze.start
        # Prepare sprite / rectangle sizing information

        self.sizing_info = { # Test
            'w': TILE_SIZE,
            'h': TILE_SIZE,
            'x': self.start_pos[0] * TILE_SIZE,
            'y': self.start_pos[1] * TILE_SIZE
        }

        self.current_pos = self.start_pos

    def handle_event(self, event : pygame.event.Event):
        movement_dir = (0, 0)
        # Handle WASD
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                movement_dir = (0, 1)
            elif event.key == pygame.K_a:
                movement_dir = (-1, 0)
            elif event.key == pygame.K_s:
                movement_dir = (0, -1)
            elif event.key == pygame.K_d:
                movement_dir = (1, 0)

        # Add handle for other inputs / Hint Key, Restart Key, Pause Key, etc.
        return movement_dir
    
    def try_move(self, maze : Maze, movement_dir : Tuple[int, int]):
        target = (self.current_pos[0] + movement_dir[0], self.current_pos[1] + movement_dir[1])

        # Check if target in bounds, open passage (not wall)
        if 0 <= target[0] < maze.w and 0 <= target[1] < maze.h and maze.grid[target[1]][target[0]] == 0:
            self.current_pos = target

            # Optionally start short movement interpolation so the sprite animates smoothly between tiles
        
        if self.current_pos == maze.exit:
            pass # Signal win condition

    def draw(self):
        pass
        # TODO: Convert grid position to screen pixels
        # Draw player sprite at location
        # If mid interpolation, draw interpolated pixel pos (Optional)
