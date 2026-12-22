class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        res = 0
        
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                res = max(res, nums[i] ^ nums[j])
        return res
