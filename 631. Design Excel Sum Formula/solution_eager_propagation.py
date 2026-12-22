class Excel:

    def __init__(self, height: int, width: str):
        self.cols = ord(width) - ord('A') + 1
        dims = height * self.cols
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
    
    def _recompute(self, cid: int) -> int:
        total = 0
        for dep, count in self.formulas[cid].items():
            total += self.vals[dep] * count
        self.vals[cid] = total
        return total

    def _propagate(self, start_id: int) -> None:
        n = len(self.vals)
        visited = [False] * n
        order = []

        def dfs(u: int) -> None:
            visited[u] = True
            for v in range(n):
                if not visited[v] and self.formulas[v] is not None and u in self.formulas[v]:
                    dfs(v)
            order.append(u)

        dfs(start_id)
        for u in reversed(order[:-1]):
            if self.formulas[u] is not None:
                self._recompute(u)

    def set(self, row: int, column: str, val: int) -> None:
        cell_id = self._cell_id(row, column)
        self.formulas[cell_id] = None
        self.vals[cell_id] = val
        self._propagate(cell_id)

    def get(self, row: int, column: str) -> int:
        return self.vals[self._cell_id(row, column)]

    def sum(self, row: int, column: str, numbers: list[str]) -> int:
        cell_id = self._cell_id(row, column)
        self.formulas[cell_id] = self._parse(numbers)
        res = self._recompute(cell_id)
        self._propagate(cell_id)
        return res


# Your Excel object will be instantiated and called as such:
# obj = Excel(height, width)
# obj.set(row,column,val)
# param_2 = obj.get(row,column)
# param_3 = obj.sum(row,column,numbers)
