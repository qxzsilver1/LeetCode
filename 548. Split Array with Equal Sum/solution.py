class Solution:
    def splitArray(self, nums: List[int]) -> bool:
        n = len(nums)

        if n < 7:
            return False

        p = [0]

        for val in nums:
            p.append(p[-1] + val)
        
        for j in range(3, n - 3):
            sums = { p[i] for i in range(1, j - 1) if p[i] == p[j] - p[i + 1] }

            for k in range(j + 2, n - 1):
                if p[k] - p[j + 1] == p[n] - p[k + 1] and p[k] - p[j + 1] in sums:
                    return True
        
        return False
