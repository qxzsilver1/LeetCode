class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        res = 1
        prefix = 0


        l = 0

        while l < n:
            r = l

            while r + 1 < n and nums[r] <= nums[r + 1]:
                r += 1
            curr_len = r - l + 1

            res = max(res, min(n, curr_len + 1))

            if l > 0 and (prefix == 1 or curr_len == 1 or nums[l - 2] <= nums[l] or nums[l - 1] <= nums[l + 1]):
                res = max(res, prefix + curr_len)
            
            prefix = curr_len
            l = r + 1
        
        return res
