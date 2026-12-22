class Excel:

    def __init__(self, height: int, width: str):
        self.rows = height
        self.cols = ord(width) - ord('A') + 1
        dims = self.rows * self.cols
        self.vals = [0] * dims
        self.formulas = [None] * dims
    
    def _cell_id(self, row: int, column: str) -> int:
        return (row - 1) * self.cols + (ord(column) - ord('A'))
    
    def _parse(self, numbers: List[str]) -> dict:
        cells = {}

        for item in numbers:
            if ':' not in item:
                cell_id = self._cell_id(int(item[1:]), item[0])
                cells[cell_id] = cells.get(cell_id, 0) + 1
            else:
                left, right = item.split(':')

                r1, r2 = int(left[1:]), int(right[1:])
                c1, c2 = ord(left[0]) - ord('A'), ord(right[0]) - ord('A')

                for r in range(r1, r2 + 1):
                    for c in range(c1, c2 + 1):
                        cell_id = (r - 1) * self.cols + c
                        cells[cell_id] = cells.get(cell_id, 0) + 1
        
        return cells
    
    def _eval(self, cell_id: int, memo: dict) -> int:
        if cell_id in memo:
            return memo[cell_id]
        
        if self.formulas[cell_id] is None:
            return self.vals[cell_id]
        
        total = 0

        for depen, cnt in self.formulas[cell_id].items():
            total += self._eval(depen, memo) * cnt
        
        memo[cell_id] = total
        return total

    def set(self, row: int, column: str, val: int) -> None:
        cell_id = self._cell_id(row, column)
        self.formulas[cell_id] = None
        self.vals[cell_id] = val

    def get(self, row: int, column: str) -> int:
        return self._eval(self._cell_id(row, column), {})

    def sum(self, row: int, column: str, numbers: list[str]) -> int:
        cell_id = self._cell_id(row, column)
        self.formulas[cell_id] = self._parse(numbers)
        return self.get(row, column)


# Your Excel object will be instantiated and called as such:
# obj = Excel(height, width)
# obj.set(row,column,val)
# param_2 = obj.get(row,column)
# param_3 = obj.sum(row,column,numbers)
