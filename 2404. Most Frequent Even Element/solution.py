class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        c = Counter(nums)
        res = -1
        max_val = 0

        for k, v in c.items():
            if k % 2 == 0:
                if v > max_val or (v == max_val and k < res):
                    max_val = v
                    res = k
        
        return res
