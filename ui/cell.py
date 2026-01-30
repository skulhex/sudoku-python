import pygame
from settings import *

FONT = None

def init():
    global FONT
    FONT = pygame.font.SysFont("roboto", 48)


def draw_cells(screen, board):
    # Отметка завершённых рядов, столбцов и блоков
    for y in range(9):
        for x in range(9):
            highlight = False

            if board.is_row_complete(y):
                highlight = True
            if board.is_col_complete(x):
                highlight = True
            if board.is_box_complete(y // 3, x // 3):
                highlight = True

            if highlight:
                pygame.draw.rect(
                    screen,
                    GREEN,
                    (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE),
                )

    # Цифры в клетках
    for y in range(9):
        for x in range(9):
            value = board.grid[y][x]
            if value != 0:
                color = BLACK if board.original[y][x] != 0 else GRAY
                text = FONT.render(str(value), True, color)
                text_rect = text.get_rect(
                    center=(
                        x * CELL_SIZE + CELL_SIZE // 2,
                        y * CELL_SIZE + CELL_SIZE // 2
                    )
                )
                screen.blit(text, text_rect)

    # Выделение выбранной клетки
    if board.selected:
        y, x = board.selected
        pygame.draw.rect(
            screen,
            BLUE,
            (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE),
            3,
        )