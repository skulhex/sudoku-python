import pygame
from settings import *

def draw_grid(screen):
    for i in range(10):
        thickness = 4 if i % 3 == 0 else 1
        pygame.draw.line(
            screen,
            BLACK,
            (0, i * CELL_SIZE),
            (WINDOW_SIZE, i * CELL_SIZE),
            thickness,
        )
        pygame.draw.line(
            screen,
            BLACK,
            (i * CELL_SIZE, 0),
            (i * CELL_SIZE, WINDOW_SIZE),
            thickness,
        )