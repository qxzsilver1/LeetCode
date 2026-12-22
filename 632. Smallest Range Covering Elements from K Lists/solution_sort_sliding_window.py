class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        items = []
        
        for i, row in enumerate(nums):
            for val in row:
                items.append((val, i))
        items.sort()

        k = len(nums)
        counts = [0] * k
        covered = 0
        left = 0
        bestL, bestR = items[0][0], items[-1][0]

        for val, group in items:
            if counts[group] == 0:
                covered += 1
            counts[group] += 1

            while covered == k:
                low, oldGroup = items[left]
                if val - low < bestR - bestL or (
                    val - low == bestR - bestL and low < bestL
                ):
                    bestL, bestR = low, val
                counts[oldGroup] -= 1
                if counts[oldGroup] == 0:
                    covered -= 1
                left += 1

        return [bestL, bestR]
