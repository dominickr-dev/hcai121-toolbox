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


if __name__ == "__main__":
    t = Board("practice")
    print(t.make_move(1, 1, "x"))  # True: X takes the center.
    print(t.make_move(1, 1, "o"))  # False: the center is occupied.
    t.print_board()