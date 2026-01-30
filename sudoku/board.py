from copy import deepcopy
from sudoku.solver import solve

class Board:
    def __init__(self, grid):
        self.original = deepcopy(grid)
        self.grid = grid
        self.selected = None

    def select(self, row, col):
        self.selected = (row, col)

    def place_number(self, num):
        if self.selected is None:
            return False

        y, x = self.selected
        if self.original[y][x] == 0:
            self.grid[y][x] = num
            return True
        return False

    def is_finished(self):
        temp = deepcopy(self.grid)
        return solve(temp)
    def is_row_complete(self, row):
        return set(self.grid[row]) == set(range(1, 10))

    def is_col_complete(self, col):
        return set(self.grid[y][col] for y in range(9)) == set(range(1, 10))

    def is_box_complete(self, box_y, box_x):
        nums = []
        for y in range(box_y * 3, box_y * 3 + 3):
            for x in range(box_x * 3, box_x * 3 + 3):
                nums.append(self.grid[y][x])
        return set(nums) == set(range(1, 10))