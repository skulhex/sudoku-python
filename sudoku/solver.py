def find_empty(board):
    for y in range(9):
        for x in range(9):
            if board[y][x] == 0:
                return y, x
    return None


def is_valid(board, num, pos):
    y, x = pos

    # row
    if num in board[y]:
        return False

    # column
    for i in range(9):
        if board[i][x] == num:
            return False

    # box
    box_x = x // 3
    box_y = y // 3

    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num:
                return False

    return True


def solve(board):
    empty = find_empty(board)
    if not empty:
        return True

    y, x = empty
    for num in range(1, 10):
        if is_valid(board, num, (y, x)):
            board[y][x] = num
            if solve(board):
                return True
            board[y][x] = 0

    return False