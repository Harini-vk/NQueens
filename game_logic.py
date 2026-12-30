class NQueensGame:

    def __init__(self, n):

        self.n = n

        self.board = [
            ["."] * n for _ in range(n)
        ]

        self.cols = set()
        self.posDiag = set()
        self.negDiag = set()

        self.place = []

    def is_safe(self, r, c):

        if c in self.cols:
            return False

        if (r + c) in self.posDiag:
            return False

        if (r - c) in self.negDiag:
            return False

        return True

    def queen_placement(self, r, c):

        if not self.is_safe(r, c):
            return False

        self.board[r][c] = "Q"

        self.cols.add(c)
        self.posDiag.add(r + c)
        self.negDiag.add(r - c)

        self.place.append((r, c))

        return True

    def undo(self):

        if not self.place:
            return False

        r, c = self.place.pop()

        self.board[r][c] = "."

        self.cols.remove(c)
        self.posDiag.remove(r + c)
        self.negDiag.remove(r - c)

        return True

    def reset(self):

        self.__init__(self.n)