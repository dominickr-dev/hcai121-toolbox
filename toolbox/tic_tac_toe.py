import random
class Board:
    def __init__(self, name):
        self.name = name
        self.board = [
            ["", "", ""],
            ["", "", ""],
            ["", "", ""],
        ]
    def make_move(self, row, column, mark):
        if not (0 <= row < 3 and 0 <= column < 3):
            return False
        if self.board[row][column] != "":
            return False
        self.board[row][column] = mark
        return True
    def print_board(self):
        for row in self.board:
            print(row)
    def winner(self):
        for row in self.board:
            if row[0] == row[1] == row[2] != "":
                return row[0]
        for i in range(2):
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != "":
                return self.board[0][i]
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != "":
            return self.board[0][0]
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != "":
            return self.board[0][2]
        return None
    def is_draw(self):
        for row in self.board:
            if "" in row:
                return False
        return self.winner() is None
    def computer_move(self):
        empty = []
        for row in range(3):
            for column in range(3):
                if self.board[row][column] == "":
                    empty.append((row, column))
        if len(empty) == 0:
            return False
        row, column = random.choice(empty)
        return self.make_move(row, column, "o")


