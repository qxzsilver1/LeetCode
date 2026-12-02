class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)
        count = [0] * n
        last = [-1] * 101
        cur = res = 0
        
        for i in range(n):
            for l in range(last[nums[i]] + 1, i + 1):
                cur += 2 * count[l] + 1
                count[l] += 1
            
            last[nums[i]] = i
            res += cur
        
        return res
