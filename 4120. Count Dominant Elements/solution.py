class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        n = len(nums)

        if n == 1:
            return 1
        
        res = 0
        
        for i in range(n):
            if i == 0:
                res += 1 if nums[i] >= nums[i + 1] else 0
            elif i == n - 1:
                res += 1 if nums[i] >= nums[i - 1] else 0
            else:
                res += 1 if nums[i] >= ((nums[i - 1] + nums[i + 1]) / 2) else 0
        
        return res
            
