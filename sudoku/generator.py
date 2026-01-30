import random
from copy import deepcopy
from sudoku.solver import is_valid

def generate_full_board():
    board = [[0 for _ in range(9)] for _ in range(9)]

    def fill():
        for y in range(9):
            for x in range(9):
                if board[y][x] == 0:
                    nums = list(range(1, 10))
                    random.shuffle(nums)
                    for num in nums:
                        if is_valid(board, num, (y, x)):
                            board[y][x] = num
                            if fill():
                                return True
                            board[y][x] = 0
                    return False
        return True

    fill()
    return board


def generate_sudoku():
    full = generate_full_board()
    puzzle = deepcopy(full)

    # фиксированное количество пустых клеток
    cells = [(y, x) for y in range(9) for x in range(9)]
    random.shuffle(cells)

    empty_cells = 81 - 32  # оставляем 32 заполненные клетки
    for i in range(empty_cells):
        y, x = cells[i]
        puzzle[y][x] = 0

    return puzzle
