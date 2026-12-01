class Solution:
    def countSteppingNumbers(self, low: int, high: int) -> list[int]:
        res = [0] if low == 0 else []

        queue = list(range(1, 10))

        for val in queue:
            if val > high:
                continue
            
            if val >= low:
                res.append(val)
            
            last = val % 10

            for digit in [last - 1, last + 1]:
                child = val * 10 + digit

                if 0 <= digit <= 9 and child <= high:
                    queue.append(child)
        
        return sorted(res)
