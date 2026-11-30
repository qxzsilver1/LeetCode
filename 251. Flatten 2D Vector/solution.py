class Vector2D:

    def __init__(self, vec: list[list[int]]):
        self.vec = vec
        self.row, self.col = 0, 0

    def next(self) -> int:
        self.hasNext()

        val = self.vec[self.row][self.col]
        self.col += 1
        return val

    def hasNext(self) -> bool:
        while self.row < len(self.vec) and self.col == len(self.vec[self.row]):
            self.row += 1
            self.col = 0
        
        return self.row < len(self.vec)


# Your Vector2D object will be instantiated and called as such:
# obj = Vector2D(vec)
# param_1 = obj.next()
# param_2 = obj.hasNext()
