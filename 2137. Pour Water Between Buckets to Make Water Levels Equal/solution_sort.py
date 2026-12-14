class Solution:
    def equalizeWater(self, buckets: list[int], loss: int) -> float:
        arr = sorted(buckets)
        n = len(arr)

        total = float(sum(arr))
        keep = 100 - loss

        prefix = 0.0

        for k in range(n):
            num = keep * total + loss * prefix
            denom = keep * n + loss * k

            if num <= arr[k] * denom:
                return num / denom
            
            prefix += arr[k]
        
        return total / n
